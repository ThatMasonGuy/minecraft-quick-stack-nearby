package tempeststudios.quickstacknearby;

import net.minecraft.client.gui.Font;
import net.minecraft.client.gui.GuiGraphicsExtractor;
import net.minecraft.world.item.ItemStack;

public final class QuickStackGraphics {
    // InventoryScreen also has an unrelated static extractRenderState in 1.21.11.
    public static final String SCREEN_RENDER = "extractRenderState";

    private final GuiGraphicsExtractor extractor;

    public QuickStackGraphics(GuiGraphicsExtractor extractor) {
        this.extractor = extractor;
    }

    public void fill(int left, int top, int right, int bottom, int color) {
        extractor.fill(left, top, right, bottom, color);
    }

    public void drawString(Font font, String text, int x, int y, int color, boolean dropShadow) {
        extractor.text(font, text, x, y, color, dropShadow);
    }

    public void renderItem(ItemStack stack, int x, int y) {
        extractor.item(stack, x, y);
    }

    public void renderItemDecorations(Font font, ItemStack stack, int x, int y) {
        extractor.itemDecorations(font, stack, x, y);
    }
}
