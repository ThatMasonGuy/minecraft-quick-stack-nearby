package tempeststudios.quickstacknearby;

import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.command.v2.CommandRegistrationCallback;

public final class QuickStackFabric implements ModInitializer {
    @Override
    public void onInitialize() {
        QuickStackNearby.initialize();
        CommandRegistrationCallback.EVENT.register((dispatcher, registry, environment) ->
                QuickStackCommands.register(dispatcher));
        QuickStackNetworking.register();
        QuickStackNearbyServerSmokeTest.registerIfEnabled();
    }
}
