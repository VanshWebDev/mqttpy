BEGIN;

ALTER TABLE public.users
DROP CONSTRAINT users_permissions_allowed_check;

ALTER TABLE public.users
ADD CONSTRAINT users_permissions_allowed_check
CHECK (
    permissions <@ ARRAY[
        'graph',
        'map',
        'adminPage',
        'machineList',
        'canOffDevice',
        'canOnDevice',
        'canSeeDeviceLocation',
        'canSeeDeviceCommand',
        'canOnLubricatorMotor',
        'canOffLubricatorMotor',
        'canConfigureDevice',
        'canSeeDeviceAvailabilityHistory',
        'canSeeDeviceHealth'
    ]::text[]
);

COMMIT;


-- use this query to add more permissions

