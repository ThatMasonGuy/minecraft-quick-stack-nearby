package tempeststudios.quickstacknearby;

import net.minecraft.core.BlockPos;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.level.Level;

import java.lang.invoke.MethodHandle;
import java.lang.invoke.MethodHandles;
import java.lang.invoke.MethodType;

final class ServerPlayerCompat {
    private ServerPlayerCompat() {
    }

    static ServerLevel serverLevel(ServerPlayer player) {
        // The Entity descriptor survives the covariant ServerPlayer.level change in 1.21.6.
        return (ServerLevel) ((Entity) player).level();
    }

    // In 1.21.2 Entity.mayInteract narrowed Level to ServerLevel. Link once
    // against named or intermediary classes, preserving virtual dispatch.
    private static final MethodHandle MAY_INTERACT = resolveMayInteract();

    private static MethodHandle resolveMayInteract() {
        MethodType signature = MethodType.methodType(boolean.class, ServerPlayer.class, ServerLevel.class, BlockPos.class);
        for (String name : new String[]{"mayInteract", "method_36971"}) {
            for (Class<?> world : new Class<?>[]{ServerLevel.class, Level.class}) {
                try {
                    MethodType type = MethodType.methodType(boolean.class, world, BlockPos.class);
                    return MethodHandles.publicLookup().findVirtual(ServerPlayer.class, name, type).asType(signature);
                } catch (NoSuchMethodException | IllegalAccessException ignored) {
                    // Try the other descriptor or namespace.
                }
            }
        }
        throw new IllegalStateException("Missing player interaction permission check");
    }

    static boolean mayInteract(ServerPlayer player, ServerLevel level, BlockPos pos) {
        try {
            return (boolean) MAY_INTERACT.invokeExact(player, level, pos);
        } catch (RuntimeException | Error failure) {
            throw failure;
        } catch (Throwable failure) {
            throw new IllegalStateException("Could not check container access", failure);
        }
    }
}
