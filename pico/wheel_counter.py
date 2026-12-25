from machine import Pin, Timer, disable_irq, enable_irq
import micropython
import time
import os
import binascii

micropython.alloc_emergency_exception_buf(100)

SENSOR_DEBOUNCE_MS = 30
QUEUE_SIZE = 32
MAX_SEQUENCE = 1000000000


class WheelCounter:

    def __init__(self, motor_pin, threshold, duration):

        self.motor = motor_pin
        self.motor.off()

        self.threshold = threshold
        self.duration = duration

        self.wheel_count = 0
        self.motor_state = 0
        
        self.motor_run_id = 0
        self.motor_started_at = 0
        self.motor_source = 0
        
        # Motor source:
        # 0 = None
        # 1 = Proximity
        # 2 = Manual

        self.auto_running = False
        self.auto_enabled = True

        self.motor_stop_at = 0
        self.active_duration = 0

        # Unique event identifiers for MQTT deduplication.
        self.boot_id = binascii.hexlify(
            os.urandom(8)
        ).decode()

        self.sequence = 0

        # Preallocated queue for completed lubrication events.
        self.event_counts = [0] * QUEUE_SIZE
        self.event_durations = [0] * QUEUE_SIZE
        self.event_sequences = [0] * QUEUE_SIZE

        self.head = 0
        self.tail = 0
        self.pending = 0

        # Hardware initialization.
        self.sensor = Pin(18, Pin.IN, Pin.PULL_UP)
        
        self.raw_state = self.sensor.value()
        self.stable_state = self.raw_state
        
        self.state_changed_at = time.ticks_ms()
        
        self.timer = Timer()
        
        self.timer.init(
            period=10,
            mode=Timer.PERIODIC,
            callback=self.control_motor,
            hard=True
        )


    # Detect a passing wheel.
    def read_wheel_sensor(self, now):
    
        current_state = self.sensor.value()
    
        # Raw sensor signal changed.
        if current_state != self.raw_state:
    
            self.raw_state = current_state
            self.state_changed_at = now
    
            return
    
        # Wait until the signal becomes stable.
        if time.ticks_diff(
            now,
            self.state_changed_at
        ) < SENSOR_DEBOUNCE_MS:
    
            return
    
        # No new stable transition.
        if current_state == self.stable_state:
            return
    
        self.stable_state = current_state
    
        # Count only a stable HIGH-to-LOW transition.
        if (
            current_state == 0
            and self.auto_enabled
            and not self.motor_state
            and self.wheel_count < self.threshold
        ):
    
            self.wheel_count += 1
    
    # Automatic motor operation.
    def control_motor(self, timer):

        now = time.ticks_ms()
        
        self.read_wheel_sensor(now)

        # Complete the running lubrication cycle.
        if self.auto_running:

            if time.ticks_diff(
                now,
                self.motor_stop_at
            ) >= 0:

                self.motor.off()
                self.motor_state = 0

                # Record the completed event.
                self.sequence += 1

                self.event_counts[self.tail] = self.wheel_count

                self.event_durations[self.tail] = (
                    self.active_duration
                )

                self.event_sequences[self.tail] = (
                    self.sequence
                )

                self.tail = (
                    self.tail + 1
                ) % QUEUE_SIZE

                self.pending += 1

                # Start counting again.
                self.wheel_count = 0
                self.auto_running = False

            return

        # Start lubrication when threshold is reached.
        if (
            self.auto_enabled
            and not self.motor_state
            and self.wheel_count >= self.threshold
            and self.pending < QUEUE_SIZE
            and self.sequence < MAX_SEQUENCE
        ):

            self.active_duration = self.duration

            self.motor_stop_at = time.ticks_add(
                now,
                self.active_duration * 1000
            )

            self.auto_running = True
            self.motor_state = 1
            
            self.motor.on()
            
            # Record automatic motor activation.
            self.motor_started_at = now
            self.motor_source = 1
            
            if self.motor_run_id >= MAX_SEQUENCE:
                self.motor_run_id = 0
            
            self.motor_run_id += 1

    # Read the next completed lubrication event.
    def get_pending_event(self):

        irq_state = disable_irq()

        try:

            if self.pending == 0:
                return None

            count = self.event_counts[self.head]
            duration = self.event_durations[self.head]
            sequence = self.event_sequences[self.head]

        finally:
            enable_irq(irq_state)

        return {
            "eventId": "{}-{}".format(
                self.boot_id,
                sequence
            ),
            "wheelCount": count,
            "lubricantDuration": duration
        }

    # Remove an event only after successful MQTT publishing.
    def confirm_published(self):

        irq_state = disable_irq()

        try:

            if self.pending > 0:

                self.head = (
                    self.head + 1
                ) % QUEUE_SIZE

                self.pending -= 1

        finally:
            enable_irq(irq_state)

    # Existing website configuration updates.
    def update_config(self, threshold, duration):

        irq_state = disable_irq()

        try:

            if (
                not self.auto_running
                and self.threshold != threshold
            ):
                self.wheel_count = 0

            self.threshold = threshold
            self.duration = duration

        finally:
            enable_irq(irq_state)

    # Existing manual ON/OFF commands.
    def manual_control(self, state):
    
        irq_state = disable_irq()
    
        try:
    
            was_off = self.motor_state == 0
    
            self.auto_running = False
            self.wheel_count = 0
    
            self.motor.value(state)
            self.motor_state = state
    
            # Record a new physical motor activation.
            if state == 1 and was_off:
    
                self.motor_started_at = time.ticks_ms()
                self.motor_source = 2
    
                if self.motor_run_id >= MAX_SEQUENCE:
                    self.motor_run_id = 0
    
                self.motor_run_id += 1
    
            # Resume automatic operation after manual OFF.
            self.auto_enabled = (state == 0)
    
        finally:
            enable_irq(irq_state)

    def enable_auto(self):

        irq_state = disable_irq()

        try:

            self.motor.off()
            self.motor_state = 0
            self.wheel_count = 0
            self.auto_running = False
            self.auto_enabled = True

        finally:
            enable_irq(irq_state)

    def shutdown(self):

        irq_state = disable_irq()

        try:

            self.auto_enabled = False
            self.auto_running = False

            self.motor.off()
            self.motor_state = 0

        finally:
            enable_irq(irq_state)

        self.timer.deinit()

    def get_motor_snapshot(self):
    
        irq_state = disable_irq()
    
        try:
    
            run_id = self.motor_run_id
            state = self.motor_state
            started_at = self.motor_started_at
            source = self.motor_source
    
        finally:
            enable_irq(irq_state)
    
        return run_id, state, started_at, source