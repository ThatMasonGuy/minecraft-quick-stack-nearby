package tempeststudios.quickstacknearby.mixin;

import org.spongepowered.asm.mixin.Mixin;
import net.minecraft.client.gui.screens.inventory.InventoryScreen;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;
import tempeststudios.quickstacknearby.QuickStackGraphics;
import tempeststudios.quickstacknearby.RecipeBookAwareButtonScreen;

// This concrete screen renders on both sides of the 1.21.2 recipe book superclass change.
@Mixin(InventoryScreen.class)
public abstract class InventoryRecipeBookMixin {
    @Inject(method = QuickStackGraphics.SCREEN_RENDER, at = @At("HEAD"), require = 1)
    private void quickStackNearby$updateButtonsOnRecipeBookRender(CallbackInfo ci) {
        if (this instanceof RecipeBookAwareButtonScreen buttonScreen) {
            buttonScreen.quickstacknearby$updateButtonPositionsFromRecipeBookRender();
        }
    }
}
