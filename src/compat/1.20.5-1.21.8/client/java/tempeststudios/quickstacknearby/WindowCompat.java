package tempeststudios.quickstacknearby;

import com.mojang.blaze3d.platform.Window;
import com.mojang.blaze3d.platform.InputConstants;
import org.lwjgl.glfw.GLFW;

public final class WindowCompat {
    private WindowCompat() {
    }

    public static boolean isKeyDown(Window window, int key) {
        return GLFW.glfwGetKey(handle(window), key) == GLFW.GLFW_PRESS;
    }

    public static InputConstants.Type keyboardType() {
        return InputConstants.Type.KEYSYM;
    }

    private static long handle(Window window) {
        return window.getWindow();
    }
}
