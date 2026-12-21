package tempeststudios.quickstacknearby;

import net.minecraft.client.Minecraft;

final class QuickStackClientNetworkingCompat {
    static boolean canSendQuickStack() {
        var connection = Minecraft.getInstance().getConnection();
        return connection != null && (QuickStackNeoForge.usesPayloads()
                ? PayloadNetwork.available(connection)
                : ChannelNetwork.CHANNEL.isRemotePresent(connection.getConnection()));
    }

    static void sendQuickStackRequest(QuickStackRequestPayload request) {
        if (QuickStackNeoForge.usesPayloads()) {
            PayloadNetwork.send(request);
        } else {
            ChannelNetwork.CHANNEL.sendToServer(request);
        }
    }
}
