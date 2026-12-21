package tempeststudios.quickstacknearby;

import net.minecraft.client.Minecraft;
import net.neoforged.bus.api.IEventBus;
import net.neoforged.neoforge.client.event.ClientTickEvent;
import net.neoforged.neoforge.client.event.RegisterKeyMappingsEvent;
import net.neoforged.neoforge.common.NeoForge;

final class QuickStackNeoClient {
    static void register(IEventBus modBus) {
        modBus.addListener(RegisterKeyMappingsEvent.class, event -> event.register(QuickStackHotkey.create()));
        NeoForge.EVENT_BUS.addListener(ClientTickEvent.Post.class,
                event -> QuickStackHotkey.tick(Minecraft.getInstance()));
    }
}
