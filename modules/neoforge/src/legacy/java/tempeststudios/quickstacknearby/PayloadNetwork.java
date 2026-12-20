package tempeststudios.quickstacknearby;

import net.minecraft.network.FriendlyByteBuf;
import net.minecraft.network.protocol.common.custom.CustomPacketPayload;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.level.ServerPlayer;
import net.neoforged.bus.api.IEventBus;
import net.neoforged.neoforge.network.event.RegisterPayloadHandlerEvent;
import net.neoforged.neoforge.network.registration.NetworkRegistry;
import net.neoforged.neoforge.network.PacketDistributor;

final class PayloadNetwork {
    static final ResourceLocation ID = ResourceIdCompat.quickStackId("quick_stack");

    static void register(IEventBus modBus) {
        modBus.addListener(RegisterPayloadHandlerEvent.class, event ->
                event.registrar(QuickStackNearby.MOD_ID).versioned("1").optional()
                        .play(ID, buf -> new Packet(QuickStackRequestPayload.read(buf)),
                                handler -> handler.server((packet, context) -> {
                                    if (context.player().orElse(null) instanceof ServerPlayer player) {
                                        context.workHandler().execute(() ->
                                                QuickStackService.handleRequest(player, packet.request()));
                                    }
                                })));
    }

    static boolean available(net.minecraft.network.protocol.common.ClientCommonPacketListener listener) {
        return NetworkRegistry.getInstance().isConnected(listener, ID);
    }

    static void send(QuickStackRequestPayload request) {
        PacketDistributor.SERVER.noArg().send(new Packet(request));
    }

    record Packet(QuickStackRequestPayload request) implements CustomPacketPayload {
        public ResourceLocation id() {
            return ID;
        }

        public void write(FriendlyByteBuf buf) {
            request.write(buf);
        }
    }
}
