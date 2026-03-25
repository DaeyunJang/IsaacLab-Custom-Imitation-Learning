    """
    Author: Daeyun
    Date: 2026-01-24
    For XR handtracking, we will have teleop active by default,
    but we can still allow users to pause/resume the recording instance with the STOP and START buttons.
    This way users can start demonstrating right away without needing to press an extra button to activate teleop,
    which is especially important for XR handtracking where users will expect to be able to start demonstrating immediately.
    """
    # Daeyun - 2026-01-24
    # In XR mode, also listen to physical keyboard R/START/STOP so users can reset or pause/resume
    # while wearing the headset (OpenXR handtracking alone does not emit those events).
    xr_keyboard_sub = None
    xr_input_iface = None
    xr_keyboard = None
    if args_cli.xr:
        import carb
        import omni.appwindow

        xr_input_iface = carb.input.acquire_input_interface()
        xr_appwindow = omni.appwindow.get_default_app_window()
        xr_keyboard = xr_appwindow.get_keyboard()

        def _xr_keyboard_handler(event, *args):
            if event.type != carb.input.KeyboardEventType.KEY_PRESS:
                return True
            key_name = event.input.name
            if key_name == "R":
                reset_recording_instance()
            elif key_name == "P":  # optional: pause
                stop_recording_instance()
            elif key_name == "O":  # optional: resume
                start_recording_instance()
            return True

        xr_keyboard_sub = xr_input_iface.subscribe_to_keyboard_events(
            xr_keyboard, lambda event, *args: _xr_keyboard_handler(event, *args)
        )
    # END of XR keyboard setup
    # Daeyun - END
