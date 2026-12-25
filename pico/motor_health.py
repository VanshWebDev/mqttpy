import math
import time
import os
import binascii

MAX_PENDING_RESULTS = 32
# Initial motor health thresholds (Amperes).
NO_LOAD_LIMIT = 0.5
NORMAL_MIN = 2.5
NORMAL_MAX = 3.5

MIN_SAMPLES = 5


def median(values):

    ordered = sorted(values)
    size = len(ordered)
    middle = size // 2

    if size % 2 == 0:
        return (
            ordered[middle - 1] + ordered[middle]
        ) / 2

    return ordered[middle]


def evaluate_motor_health(baseline_samples, running_samples):

    # Ignore invalid sensor readings.
    baseline = [
        value for value in baseline_samples
        if isinstance(value, (int, float))
        and math.isfinite(value)
    ]

    running = [
        value for value in running_samples
        if isinstance(value, (int, float))
        and math.isfinite(value)
    ]

    # Do not classify the motor without enough readings.
    if (
        len(baseline) < MIN_SAMPLES
        or len(running) < MIN_SAMPLES
    ):
        return {
            "status": "unknown",
            "errorCode": "INSUFFICIENT_CURRENT_READINGS"
        }

    baseline_current = median(baseline)
    running_current = median(running)

    current_difference = (
        running_current - baseline_current
    )

    if current_difference < -NO_LOAD_LIMIT:
        status = "unknown"
        error_code = "UNEXPECTED_CURRENT_DIRECTION"

    elif current_difference <= NO_LOAD_LIMIT:
        status = "fault"
        error_code = "MOTOR_CURRENT_NOT_DETECTED"

    elif current_difference < NORMAL_MIN:
        status = "warning"
        error_code = "MOTOR_CURRENT_TOO_LOW"

    elif current_difference > NORMAL_MAX:
        status = "warning"
        error_code = "MOTOR_CURRENT_TOO_HIGH"

    else:
        status = "healthy"
        error_code = None

    return {
        "status": status,
        "errorCode": error_code,
        "baselineCurrentA": round(baseline_current, 3),
        "runningCurrentA": round(running_current, 3),
        "currentDifferenceA": round(current_difference, 3),
        "peakCurrentA": round(max(running), 3),
        "sampleCount": len(running)
    }
    

SAMPLE_INTERVAL_MS = 100
STARTUP_IGNORE_MS = 200
BASELINE_MAX_AGE_MS = 3000
BASELINE_SIZE = 10
RUNNING_SAMPLE_TARGET = 7
AUTO_MAX_TEST_TIME_MS = 2000
MANUAL_MAX_TEST_TIME_MS = 8000


class MotorHealthMonitor:

    def __init__(self, read_current, get_motor_snapshot):

        self.read_current = read_current
        self.get_motor_snapshot = get_motor_snapshot

        self.idle_samples = []
        self.baseline_samples = []
        self.running_samples = []
        
        self.pending_results = []
        
        self.boot_id = binascii.hexlify(
            os.urandom(8)
        ).decode()

        self.run_id = 0
        self.source = 0
        self.reported = True

        self.last_sample_at = None
        self.off_since = time.ticks_ms()


    def report_result(self):
    
        result = evaluate_motor_health(
            self.baseline_samples,
            self.running_samples
        )
    
        result["runId"] = self.run_id
    
        result["eventId"] = "{}-{}".format(
            self.boot_id,
            self.run_id
        )
    
        result["source"] = (
            "proximity"
            if self.source == 1
            else "manual"
        )
    
        result["baselineSampleCount"] = len(
            self.baseline_samples
        )
    
        result["runningSampleCount"] = len(
            self.running_samples
        )
    
        # Prevent unlimited memory consumption.
        if len(self.pending_results) >= MAX_PENDING_RESULTS:
    
            self.pending_results.pop(0)
    
            print("[MOTOR HEALTH] Queue full. Oldest result discarded.")
    
        # Queue the result for MQTT publishing.
        self.pending_results.append(result)
    
        self.reported = True
    
        print("\n========== MOTOR HEALTH ==========")
        print(result)
        print("==================================\n")

    def get_pending_result(self):
    
        if not self.pending_results:
            return None
    
        return self.pending_results[0]
    
    
    def confirm_published(self, event_id):
    
        if (
            self.pending_results
            and self.pending_results[0]["eventId"] == event_id
        ):
    
            self.pending_results.pop(0)

    def poll(self):

        run_id, state, started_at, source = (
            self.get_motor_snapshot()
        )

        now = time.ticks_ms()

        # Detect a new motor activation.
        if run_id != self.run_id:

            # Finish previous test if necessary.
            if not self.reported:
                self.report_result()

            if run_id > self.run_id + 1:
                print("[MOTOR HEALTH] Missed motor activations")

            self.run_id = run_id
            self.source = source
            self.reported = False

            # Only use recent readings taken before
            # the motor was activated.
            self.baseline_samples = [
                value
                for timestamp, value in self.idle_samples
                if 0 <= time.ticks_diff(
                    started_at,
                    timestamp
                ) <= BASELINE_MAX_AGE_MS
            ]

            self.running_samples = []
            self.idle_samples = []
            self.off_since = None


        # Motor is OFF.
        if state == 0:

            if not self.reported:
                self.report_result()

            if self.off_since is None:
                self.off_since = now

            # Allow current to settle after motor OFF.
            if time.ticks_diff(
                now,
                self.off_since
            ) < STARTUP_IGNORE_MS:

                return


        # Motor is ON.
        else:

            self.off_since = None

            if self.reported:
                return

            elapsed = time.ticks_diff(
                now,
                started_at
            )

            # Ignore startup current transient.
            if elapsed < STARTUP_IGNORE_MS:
                return

            # Finish test even if the sensor is unavailable.
            max_test_time = (
                MANUAL_MAX_TEST_TIME_MS
                if self.source == 2
                else AUTO_MAX_TEST_TIME_MS
            )
            
            if elapsed >= max_test_time:
                self.report_result()
                return


        # Limit sampling frequency.
        if self.last_sample_at is not None:

            if time.ticks_diff(
                now,
                self.last_sample_at
            ) < SAMPLE_INTERVAL_MS:

                return

        self.last_sample_at = now


        # Read INA260 outside the hardware interrupt.
        try:

            current = self.read_current()

        except Exception:
            return

        if not math.isfinite(current):
            return


        # Reject a reading if the motor changed state
        # during the I2C operation.
        new_run_id, new_state, _, _ = (
            self.get_motor_snapshot()
        )

        if (
            new_run_id != run_id
            or new_state != state
        ):
            return


        # Collect baseline readings.
        if state == 0:

            self.idle_samples.append(
                (time.ticks_ms(), current)
            )

            if len(self.idle_samples) > BASELINE_SIZE:
                self.idle_samples.pop(0)


        # Collect motor running readings.
        else:

            self.running_samples.append(current)

            if (
                len(self.running_samples)
                >= RUNNING_SAMPLE_TARGET
            ):
                self.report_result()