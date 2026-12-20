package tempeststudios.quickstacknearby;

import net.minecraft.server.level.ServerPlayer;
import net.neoforged.api.distmarker.Dist;
import net.neoforged.bus.api.IEventBus;
import net.neoforged.fml.common.Mod;
import net.neoforged.fml.loading.FMLEnvironment;
import net.neoforged.neoforge.common.NeoForge;
import net.neoforged.neoforge.event.RegisterCommandsEvent;
import net.neoforged.neoforge.network.event.RegisterPayloadHandlersEvent;

@Mod("quickstacknearby")
public final class QuickStackNeoForge {
    public QuickStackNeoForge(IEventBus modBus) {
        QuickStackNearby.initialize();
        NeoForge.EVENT_BUS.addListener(RegisterCommandsEvent.class,
                event -> QuickStackCommands.register(event.getDispatcher()));
        modBus.addListener(RegisterPayloadHandlersEvent.class, event ->
                event.registrar("1").optional().playToServer(
                        QuickStackModernPayloadCompat.TYPE, QuickStackModernPayloadCompat.CODEC,
                        (packet, context) -> {
                            if (context.player() instanceof ServerPlayer player) {
                                QuickStackService.handleRequest(player, packet.request());
                            }
                        }));
        if (FMLEnvironment.dist == Dist.CLIENT) {
            QuickStackNeoClient.register(modBus);
        }
    }
}
