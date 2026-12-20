package tempeststudios.quickstacknearby;

import net.neoforged.api.distmarker.Dist;
import net.neoforged.bus.api.IEventBus;
import net.neoforged.fml.common.Mod;
import net.neoforged.fml.loading.FMLEnvironment;
import net.neoforged.neoforge.common.NeoForge;
import net.neoforged.neoforge.event.RegisterCommandsEvent;

@Mod("quickstacknearby")
public final class QuickStackNeoForge {
    public QuickStackNeoForge(IEventBus modBus) {
        QuickStackNearby.initialize();
        NeoForge.EVENT_BUS.addListener(RegisterCommandsEvent.class,
                event -> QuickStackCommands.register(event.getDispatcher()));
        if (usesPayloads()) {
            PayloadNetwork.register(modBus);
        } else {
            ChannelNetwork.register();
        }
        if (FMLEnvironment.dist == Dist.CLIENT) {
            QuickStackNeoClient.register(modBus);
        }
    }

    // NeoForge replaced SimpleChannel with registered custom payloads in 20.4.
    static boolean usesPayloads() {
        try {
            Class.forName("net.neoforged.neoforge.network.event.RegisterPayloadHandlerEvent", false,
                    QuickStackNeoForge.class.getClassLoader());
            return true;
        } catch (ClassNotFoundException absent) {
            return false;
        }
    }
}
