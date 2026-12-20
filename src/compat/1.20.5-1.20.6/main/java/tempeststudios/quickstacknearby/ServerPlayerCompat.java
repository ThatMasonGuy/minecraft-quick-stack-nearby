package tempeststudios.quickstacknearby;

import net.minecraft.core.BlockPos;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;

final class ServerPlayerCompat {
    private ServerPlayerCompat() {
    }

    static ServerLevel serverLevel(ServerPlayer player) {
        return player.serverLevel();
    }

    static boolean mayInteract(ServerPlayer player, ServerLevel level, BlockPos pos) {
        return player.mayInteract(level, pos);
    }
}
