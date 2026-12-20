package tempeststudios.quickstacknearby;

import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.network.chat.Component;
import net.minecraft.client.gui.screens.inventory.InventoryScreen;
import net.minecraft.client.gui.screens.inventory.AbstractContainerScreen;

import java.util.Arrays;

public final class QuickStackNearbySmokeTest {
    private static final String SMOKE_TEST_PROPERTY = "quickstacknearby.smokeTest";
    private static final int PASS_AFTER_TICKS = 120;
    private static final long MIN_TICK_WINDOW_NANOS = 8_000_000_000L;

    private static int ticks;
    private static long firstTickNanos;
    private static boolean complete;
    private static boolean screenCompatChecked;

    private QuickStackNearbySmokeTest() {
    }

    public static void registerIfEnabled() {
        if (!Boolean.getBoolean(SMOKE_TEST_PROPERTY)) {
            return;
        }

        System.out.println("[QuickStackNearby] Automated client smoke test armed.");
        ClientTickEvents.END_CLIENT_TICK.register(QuickStackNearbySmokeTest::tick);
    }

    private static void tick(Minecraft client) {
        if (complete) {
            return;
        }

        if (ticks == 0) {
            firstTickNanos = System.nanoTime();
        }
        ticks++;
        if (!screenCompatChecked && ticks >= 5) {
            if (!QuickStackRulesButtonScreen.class.isAssignableFrom(InventoryScreen.class)
                    || Arrays.stream(AbstractContainerScreen.class.getDeclaredMethods())
                    .noneMatch(method -> method.getName().contains("quickStackNearby$onMouseClicked"))) {
                throw new IllegalStateException("Missing inventory or mouse injection");
            }
            QuickStackIconButton button = new QuickStackIconButton(8, 8, Component.literal("Smoke"), pressed -> {});
            if (!button.isMouseOver(10, 10) || button.isMouseOver(2, 2)) {
                throw new IllegalStateException("Button hit test failed");
            }
            SmokeScreen smokeScreen = new SmokeScreen();
            ClientScreenCompat.setScreen(client, smokeScreen);
            ClientScreenCompat.setScreen(client, null);
            screenCompatChecked = true;
            System.out.println("QUICKSTACKNEARBY_SCREEN_COMPAT_PASS");
        }
        if (ticks < PASS_AFTER_TICKS || System.nanoTime() - firstTickNanos < MIN_TICK_WINDOW_NANOS) {
            return;
        }

        complete = true;
        System.out.println(
                "QUICKSTACKNEARBY_SMOKE_TEST_PASS minecraftProfile="
                        + System.getProperty("quickstacknearby.smokeMinecraftProfile", "unknown")
                        + " gameVersion="
                        + System.getProperty("quickstacknearby.smokeGameVersion", "unknown")
                        + " releaseProfile="
                        + System.getProperty("quickstacknearby.smokeReleaseProfile", "unknown")
                        + " installSet="
                        + System.getProperty("quickstacknearby.smokeInstallSet", "unknown")
                        + " injectedMods="
                        + System.getProperty("fabric.addMods", "unknown")
        );
        client.stop();
    }

    private static final class SmokeScreen extends QuickStackRulesScreenBase {
        private SmokeScreen() {
            super(Component.literal("Quick Stack Smoke"));
        }

        @Override
        protected void paintScreen(GuiGraphics guiGraphics, int mouseX, int mouseY, float partialTick) {
        }
    }
}
