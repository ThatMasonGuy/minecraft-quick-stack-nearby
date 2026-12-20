package tempeststudios.quickstacknearby;

import net.minecraft.client.Minecraft;

final class QuickStackClientNetworkingCompat {
    static boolean canSendQuickStack() {
        var connection = Minecraft.getInstance().getConnection();
        return connection != null && connection.hasChannel(QuickStackModernPayloadCompat.TYPE);
    }

    static void sendQuickStackRequest(QuickStackRequestPayload request) {
        Minecraft.getInstance().getConnection().send(new QuickStackModernPayloadCompat.Packet(request));
    }
}
