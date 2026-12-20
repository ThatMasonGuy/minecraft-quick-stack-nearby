package tempeststudios.quickstacknearby;

import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.minecraft.client.KeyMapping;

import java.lang.reflect.Method;

public final class QuickStackNearbyClient implements ClientModInitializer {
    @Override
    public void onInitializeClient() {
        registerKeyMapping(QuickStackHotkey.create());
        ClientTickEvents.END_CLIENT_TICK.register(QuickStackHotkey::tick);
        QuickStackNearbySmokeTest.registerIfEnabled();
    }

    private static KeyMapping registerKeyMapping(KeyMapping keyMapping) {
        Throwable failure = null;
        for (String helperClassName : new String[]{
                "net.fabricmc.fabric.api.client.keymapping.v1.KeyMappingHelper",
                "net.fabricmc.fabric.api.client.keybinding.v1.KeyBindingHelper"
        }) {
            for (String methodName : new String[]{"registerKeyMapping", "registerKeyBinding"}) {
                try {
                    Class<?> helperClass = Class.forName(helperClassName);
                    Method register = helperClass.getMethod(methodName, KeyMapping.class);
                    Object registered = register.invoke(null, keyMapping);
                    return registered instanceof KeyMapping ? (KeyMapping) registered : keyMapping;
                } catch (ReflectiveOperationException | RuntimeException e) {
                    failure = e;
                }
            }
        }

        IllegalStateException exception = new IllegalStateException("Failed to register keybinding");
        if (failure != null) {
            exception.addSuppressed(failure);
        }
        throw exception;
    }
}
