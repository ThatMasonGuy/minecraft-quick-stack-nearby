package tempeststudios.quickstacknearby.installed.mixin;

import java.util.Arrays;
import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.screens.TitleScreen;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Unique;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;
import net.minecraft.client.gui.screens.inventory.AbstractContainerScreen;
import net.minecraft.client.gui.screens.inventory.InventoryScreen;
import net.minecraft.network.chat.Component;
import tempeststudios.quickstacknearby.QuickStackIconButton;
import tempeststudios.quickstacknearby.QuickStackRulesButtonScreen;
import tempeststudios.quickstacknearby.QuickStackRulesScreen;

@Mixin(TitleScreen.class)
public abstract class TitleScreenProbe {
    @Unique private int quickstacknearby$ticks;

    @Inject(method = "tick", at = @At("TAIL"))
    private void quickstacknearby$check(CallbackInfo ci) throws ClassNotFoundException {
        if (!Boolean.getBoolean("quickstacknearby.installedTest") || ++quickstacknearby$ticks != 60) {
            return;
        }
        if (!QuickStackRulesButtonScreen.class.isAssignableFrom(InventoryScreen.class)
                || Arrays.stream(AbstractContainerScreen.class.getDeclaredMethods())
                .noneMatch(method -> method.getName().contains("quickStackNearby$onMouseClicked"))) {
            throw new IllegalStateException("Missing inventory button or secondary click injection");
        }
        Class.forName(QuickStackRulesScreen.class.getName());
        var button = new QuickStackIconButton(8, 8, Component.literal("Smoke"), pressed -> {});
        if (!button.isMouseOver(10, 10) || button.isMouseOver(2, 2)) {
            throw new IllegalStateException("Quick stack button hit test failed");
        }
        System.out.println("QUICKSTACKNEARBY_NEOFORGE_CLIENT_PASS inventory=true click=true button=true");
        Minecraft.getInstance().stop();
    }
}
