package tempeststudios.quickstacknearby;

import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.entity.Entity;

final class ServerPlayerCompat {
    private ServerPlayerCompat() {
    }

    static ServerLevel serverLevel(ServerPlayer player) {
        // The Entity descriptor survives the covariant ServerPlayer.level change in 1.21.6.
        return (ServerLevel) ((Entity) player).level();
    }
}
