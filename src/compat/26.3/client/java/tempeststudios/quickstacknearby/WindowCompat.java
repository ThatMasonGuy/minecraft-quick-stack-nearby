package tempeststudios.quickstacknearby;

import com.mojang.blaze3d.platform.Window;
import com.mojang.blaze3d.platform.InputConstants;

public final class WindowCompat {
    private WindowCompat() {
    }

    public static boolean isKeyDown(Window window, int key) {
        return InputConstants.isKeyDown(key);
    }

    public static InputConstants.Type keyboardType() {
        return InputConstants.Type.KEYBOARD;
    }
}
