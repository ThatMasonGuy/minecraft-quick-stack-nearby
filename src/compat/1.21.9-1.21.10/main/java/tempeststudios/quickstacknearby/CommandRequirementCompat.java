package tempeststudios.quickstacknearby;

import com.mojang.brigadier.arguments.ArgumentType;
import com.mojang.brigadier.arguments.IntegerArgumentType;
import net.minecraft.commands.CommandSourceStack;
import net.minecraft.server.MinecraftServer;

import java.util.function.Predicate;

final class CommandRequirementCompat {
    private CommandRequirementCompat() {
    }

    static Predicate<CommandSourceStack> opRequired() {
        return source -> ServerPermissionCompat.hasCommandLevel(source, 2);
    }

    static ArgumentType<Integer> boundedInteger(int minimum, int maximum) {
        return IntegerArgumentType.integer(minimum, maximum);
    }

    static String verifyForSmoke(MinecraftServer server) {
        return "legacy-unprobed";
    }
}
