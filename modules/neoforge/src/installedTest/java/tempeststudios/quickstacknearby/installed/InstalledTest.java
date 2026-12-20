package tempeststudios.quickstacknearby.installed;

import io.netty.buffer.Unpooled;
import java.util.List;
import net.minecraft.core.BlockPos;
import net.minecraft.network.FriendlyByteBuf;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.Container;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.block.Blocks;
import net.neoforged.fml.common.Mod;
import net.neoforged.neoforge.common.NeoForge;
import net.neoforged.neoforge.common.util.FakePlayerFactory;
import net.neoforged.neoforge.event.server.ServerStartedEvent;
import tempeststudios.quickstacknearby.QuickStackMoveEngine;
import tempeststudios.quickstacknearby.QuickStackRequestPayload;
import tempeststudios.quickstacknearby.QuickStackServerConfig;
import tempeststudios.quickstacknearby.QuickStackService;

@Mod("quickstacknearby_test")
public final class InstalledTest {
    public InstalledTest() {
        if (Boolean.getBoolean("quickstacknearby.installedTest")) {
            NeoForge.EVENT_BUS.addListener(ServerStartedEvent.class, event -> verify(event.getServer()));
        }
    }

    private static void verify(MinecraftServer server) {
        if (!server.isDedicatedServer() || !"127.0.0.1".equals(server.getLocalIp())) {
            throw new IllegalStateException("Use only a disposable loopback test world");
        }
        var config = QuickStackServerConfig.getInstance();
        if (config.horizontalRadius() != 6 || config.verticalRadius() != 3) {
            throw new IllegalStateException("Expected isolated range 6 x 3");
        }
        var result = QuickStackMoveEngine.runSelfTest();
        if (!result.passed() || result.result().itemsMoved() != 48) {
            throw new IllegalStateException("Move, rules or double chest regression");
        }
        var level = server.overworld();
        ServerPlayer player = FakePlayerFactory.getMinecraft(level);
        player.setPos(0.5, 80, 0.5);
        BlockPos pos = new BlockPos(1, 80, 0);
        level.setBlockAndUpdate(pos, Blocks.CHEST.defaultBlockState());
        Container chest = (Container) level.getBlockEntity(pos);
        chest.setItem(0, new ItemStack(Items.DIRT, 12));
        var inventory = player.getInventory();
        inventory.setItem(0, new ItemStack(Items.DIRT, 5));
        inventory.setItem(9, new ItemStack(Items.DIRT, 12));
        inventory.setItem(10, new ItemStack(Items.DIRT, 7));
        inventory.setItem(11, new ItemStack(Items.STICK, 9));
        var request = new QuickStackRequestPayload(List.of(
                new QuickStackRequestPayload.SlotRule(9, false, 2),
                new QuickStackRequestPayload.SlotRule(10, true, 0)));
        var buf = new FriendlyByteBuf(Unpooled.buffer());
        try {
            request.write(buf);
            var decoded = QuickStackRequestPayload.read(buf);
            if (!decoded.equals(request) || buf.isReadable()
                    || QuickStackService.handleRequest(player, decoded).itemsMoved() != 10
                    || QuickStackService.handleRequest(player, decoded).itemsMoved() != 0
                    || chest.getItem(0).getCount() != 22 || inventory.getItem(0).getCount() != 5
                    || inventory.getItem(9).getCount() != 2 || inventory.getItem(10).getCount() != 7
                    || inventory.getItem(11).getCount() != 9) {
                throw new IllegalStateException("Server request or slot protection failed");
            }
        } finally {
            buf.release();
        }
        System.out.println("QUICKSTACKNEARBY_NEOFORGE_SERVER_PASS selfTestItemsMoved=48 chest=22 repeat=0 range=6x3");
        server.halt(false);
    }
}
