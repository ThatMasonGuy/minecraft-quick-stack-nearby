package tempeststudios.quickstacknearby;

import com.mojang.brigadier.arguments.ArgumentType;
import net.minecraft.commands.CommandSourceStack;
import com.mojang.brigadier.StringReader;
import com.mojang.brigadier.exceptions.CommandSyntaxException;
import net.minecraft.commands.Commands;
import net.minecraft.commands.arguments.IntegerArgument;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.permissions.LevelBasedPermissionSet;
import net.minecraft.server.permissions.PermissionCheck;
import net.minecraft.server.permissions.PermissionSet;
import net.minecraft.server.permissions.Permissions;

import java.util.function.Predicate;

final class CommandRequirementCompat {
    private CommandRequirementCompat() {
    }

    static Predicate<CommandSourceStack> opRequired() {
        // 26.4 requires a serializable vanilla permission predicate.
        return Commands.hasPermission(new PermissionCheck.Require(Permissions.COMMANDS_GAMEMASTER));
    }

    static ArgumentType<Integer> boundedInteger(int minimum, int maximum) {
        return IntegerArgument.integer(minimum, maximum);
    }

    private static boolean rejects(ArgumentType<Integer> argument, String value) {
        try {
            argument.parse(new StringReader(value));
            return false;
        } catch (CommandSyntaxException expected) {
            return true;
        }
    }

    static String verifyForSmoke(MinecraftServer server) {
        var requirement = opRequired();
        var source = server.createCommandSourceStack();
        if (requirement.test(source.withPermission(PermissionSet.NO_PERMISSIONS))
                || requirement.test(source.withPermission(LevelBasedPermissionSet.MODERATOR))
                || !requirement.test(source.withPermission(LevelBasedPermissionSet.GAMEMASTER))
                || !requirement.test(source.withPermission(PermissionSet.ALL_PERMISSIONS))) {
            throw new IllegalStateException("Quick Stack range command permission probe failed.");
        }
        var horizontal = boundedInteger(0, 32);
        var vertical = boundedInteger(0, 16);
        try {
            if (horizontal.parse(new StringReader("0")) != 0
                    || horizontal.parse(new StringReader("32")) != 32
                    || vertical.parse(new StringReader("16")) != 16
                    || !rejects(horizontal, "-1") || !rejects(horizontal, "33")
                    || !rejects(vertical, "17")) {
                throw new IllegalStateException("Quick Stack range argument probe failed.");
            }
        } catch (CommandSyntaxException exception) {
            throw new IllegalStateException("Quick Stack range argument probe failed.", exception);
        }
        return "pass";
    }
}
