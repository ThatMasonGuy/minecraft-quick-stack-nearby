package tempeststudios.quickstacknearby.loopback;

import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.screens.inventory.InventoryScreen;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Unique;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;
import tempeststudios.quickstacknearby.QuickStackIconButton;
import tempeststudios.quickstacknearby.QuickStackRuleStore;
import tempeststudios.quickstacknearby.QuickStackRulesScreen;

@Mixin(Minecraft.class)
public abstract class InventoryProbe {
    @Unique private int qsn$phase;
    @Unique private int qsn$ticks;

    @Inject(method = "tick", at = @At("TAIL"))
    private void qsn$test(CallbackInfo ci) {
        Minecraft client = (Minecraft) (Object) this;
        String target = System.getProperty("quickstacknearby.loopback");
        if (target == null || !target.startsWith("127.0.0.1:") || client.player == null
                || client.getCurrentServer() == null || !target.equals(client.getCurrentServer().ip)) {
            return;
        }
        var inventory = client.player.getInventory();
        if (qsn$phase == 0) {
            if (client.screen != null || inventory.getItem(9).getCount() != 12
                    || inventory.getItem(10).getCount() != 7 || inventory.getItem(11).getCount() != 9) {
                return;
            }
            client.setScreen(new InventoryScreen(client.player));
            qsn$phase++;
        } else if (++qsn$ticks % 15 == 0) {
            if (qsn$phase == 1) {
                InventoryScreen screen = (InventoryScreen) client.screen;
                QuickStackIconButton button = qsn$button(screen);
                if (!screen.mouseClicked(button.getX() + 2, button.getY() + 2, 1)
                        || !(client.screen instanceof QuickStackRulesScreen)) {
                    throw new IllegalStateException("Right click failed to open the rules screen");
                }
                qsn$phase++;
            } else if (qsn$phase == 2) {
                var store = QuickStackRuleStore.getInstance();
                var rules = store.playerRules();
                if (Boolean.getBoolean("quickstacknearby.rejoin")) {
                    if (!rules.ruleFor(10).locked || rules.ruleFor(9).keepCount != 2) {
                        throw new IllegalStateException("Lost settings on reconnect");
                    }
                } else {
                    rules.mutableRuleFor(10).locked = true;
                    rules.mutableRuleFor(9).keepCount = 2;
                    store.save();
                }
                client.setScreen(new InventoryScreen(client.player));
                qsn$phase++;
            } else if (qsn$phase == 3 || qsn$phase == 4) {
                if (qsn$phase == 4 && inventory.getItem(9).getCount() != 2) {
                    return;
                }
                InventoryScreen screen = (InventoryScreen) client.screen;
                QuickStackIconButton button = qsn$button(screen);
                if (!screen.mouseClicked(button.getX() + 2, button.getY() + 2, 0)) {
                    throw new IllegalStateException("Left click failed");
                }
                qsn$phase++;
            } else if (qsn$phase == 5) {
                if (inventory.getItem(0).getCount() != 5 || inventory.getItem(9).getCount() != 2
                        || inventory.getItem(10).getCount() != 7 || inventory.getItem(11).getCount() != 9) {
                    throw new IllegalStateException("Incorrect synchronized inventory");
                }
                System.out.println("QUICKSTACKNEARBY_CONNECTED_PASS keep=2 locked=7 hotbar=5 unmatched=9");
                qsn$phase++;
                client.stop();
            }
        }
    }

    @Unique
    private static QuickStackIconButton qsn$button(InventoryScreen screen) {
        return screen.children().stream().filter(QuickStackIconButton.class::isInstance)
                .map(QuickStackIconButton.class::cast).findFirst().orElseThrow();
    }
}
