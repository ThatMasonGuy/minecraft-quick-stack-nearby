import com.mojang.blaze3d.platform.InputConstants;
import io.netty.buffer.Unpooled;
import net.minecraft.SharedConstants;
import net.minecraft.client.input.MouseButtonEvent;
import net.minecraft.client.input.MouseButtonInfo;
import net.minecraft.core.component.DataComponents;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.data.registries.VanillaRegistries;
import net.minecraft.network.FriendlyByteBuf;
import net.minecraft.network.chat.Component;
import net.minecraft.server.Bootstrap;
import net.minecraft.world.SimpleContainer;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import tempeststudios.quickstacknearby.QuickStackIconButton;
import tempeststudios.quickstacknearby.QuickStackMoveEngine;
import tempeststudios.quickstacknearby.QuickStackRequestPayload;
import tempeststudios.quickstacknearby.smoke.MoveChecks;

import java.util.List;
import java.util.concurrent.atomic.AtomicInteger;

// Run with --init-script scripts/direct-probe.gradle on a stable 26.3 or 26.4 game.
class QuickStackDirectProbe {
    public static void main(String[] args) {
        SharedConstants.tryDetectVersion();
        Bootstrap.bootStrap();
        BuiltInRegistries.DATA_COMPONENT_INITIALIZERS
                .build(VanillaRegistries.createReloadableLookup(VanillaRegistries.createWorldLookup()))
                .forEach(components -> components.apply());

        var result = MoveChecks.runSelfTest();
        if (!result.passed()) {
            throw new AssertionError(result);
        }
        verifyItemComponents();
        verifyPayloadCodec();
        Bootstrap.realStdoutPrintln("QUICKSTACK_DIRECT_ENGINE_PASS: " + result
                + "; item component isolation and payload codec passed");
        // 26.3 widgets can be constructed and clicked without a client singleton.
        // 26.4 AbstractWidget hit testing depends on initialized Minecraft input state.
        if (List.of(args).contains("--button-probe")) {
            verifySdlSecondaryClick();
            Bootstrap.realStdoutPrintln("QUICKSTACK_DIRECT_SDL_SECONDARY_CLICK_PASS");
        }
    }

    private static void verifyItemComponents() {
        SimpleContainer source = new SimpleContainer(36);
        ItemStack named = new ItemStack(Items.COBBLESTONE, 3);
        named.set(DataComponents.CUSTOM_NAME, Component.literal("Keep separate"));
        source.setItem(9, named);
        SimpleContainer plainChest = new SimpleContainer(2);
        plainChest.setItem(0, new ItemStack(Items.COBBLESTONE, 5));

        var result = QuickStackMoveEngine.moveMatchingItems(source, 9, 36,
                List.of(QuickStackMoveEngine.Target.fromCurrentContents(plainChest)));
        if (!result.equals(QuickStackMoveEngine.Result.empty()) || source.getItem(9).getCount() != 3
                || plainChest.getItem(0).getCount() != 5 || !plainChest.getItem(1).isEmpty()) {
            throw new AssertionError("Differently named item incorrectly moved into a plain-item chest.");
        }
    }

    private static void verifyPayloadCodec() {
        var payload = new QuickStackRequestPayload(List.of(
                new QuickStackRequestPayload.SlotRule(9, false, 4),
                new QuickStackRequestPayload.SlotRule(10, true, 0)));
        FriendlyByteBuf buf = new FriendlyByteBuf(Unpooled.buffer());
        try {
            payload.write(buf);
            var decoded = QuickStackRequestPayload.read(buf);
            if (!payload.equals(decoded) || buf.readableBytes() != 0) {
                throw new AssertionError(decoded);
            }
        } finally {
            buf.release();
        }
    }

    private static void verifySdlSecondaryClick() {
        AtomicInteger primary = new AtomicInteger();
        AtomicInteger secondary = new AtomicInteger();
        QuickStackIconButton button = new QuickStackIconButton(10, 10, Component.empty(),
                ignored -> primary.incrementAndGet(), ignored -> secondary.incrementAndGet());
        MouseButtonEvent right = new MouseButtonEvent(12, 12,
                new MouseButtonInfo(InputConstants.MOUSE_BUTTON_RIGHT, 0));

        if (!button.mouseClicked(right, false) || secondary.get() != 1 || primary.get() != 0) {
            throw new AssertionError("SDL secondary click was not handled exclusively.");
        }
    }
}
