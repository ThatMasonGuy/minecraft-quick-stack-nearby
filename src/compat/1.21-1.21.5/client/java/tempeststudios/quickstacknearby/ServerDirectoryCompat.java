package tempeststudios.quickstacknearby;

import net.minecraft.server.MinecraftServer;

import java.io.File;
import java.lang.reflect.Method;
import java.nio.file.Path;

final class ServerDirectoryCompat {
    private ServerDirectoryCompat() {
    }

    static Path path(MinecraftServer server) {
        // File in 1.20.5/6, Path since 1.21. Support both named and intermediary jars.
        for (String name : new String[]{"getServerDirectory", "method_3831"}) {
            try {
                Method accessor = MinecraftServer.class.getMethod(name);
                Object value = accessor.invoke(server);
                return value instanceof File file ? file.toPath() : (Path) value;
            } catch (NoSuchMethodException ignored) {
                // Try the runtime namespace.
            } catch (ReflectiveOperationException ex) {
                throw new IllegalStateException("Cannot read server directory", ex);
            }
        }
        throw new IllegalStateException("Missing server directory accessor");
    }
}
