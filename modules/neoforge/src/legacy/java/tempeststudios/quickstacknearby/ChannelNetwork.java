package tempeststudios.quickstacknearby;

import java.util.Optional;
import net.neoforged.neoforge.network.NetworkRegistry;
import net.neoforged.neoforge.network.PlayNetworkDirection;
import net.neoforged.neoforge.network.simple.SimpleChannel;

final class ChannelNetwork {
    static final SimpleChannel CHANNEL = NetworkRegistry.newSimpleChannel(
            ResourceIdCompat.quickStackId("quick_stack"), () -> "1", "1"::equals, "1"::equals);

    static void register() {
        CHANNEL.registerMessage(0, QuickStackRequestPayload.class,
                QuickStackRequestPayload::write, QuickStackRequestPayload::read, (request, context) -> {
                    var player = context.getSender();
                    if (player != null) {
                        context.enqueueWork(() -> QuickStackService.handleRequest(player, request));
                    }
                    context.setPacketHandled(true);
                }, Optional.of(PlayNetworkDirection.PLAY_TO_SERVER));
    }
}
