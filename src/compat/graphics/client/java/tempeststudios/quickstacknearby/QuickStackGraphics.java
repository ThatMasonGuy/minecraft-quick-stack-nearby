package tempeststudios.quickstacknearby;

import net.minecraft.client.gui.Font;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.world.item.ItemStack;

public final class QuickStackGraphics {
    // InventoryScreen also has an unrelated static extractRenderState in 1.21.11.
    public static final String SCREEN_RENDER = "render";

    private final GuiGraphics graphics;

    public QuickStackGraphics(GuiGraphics graphics) {
        this.graphics = graphics;
    }

    public void fill(int left, int top, int right, int bottom, int color) {
        graphics.fill(left, top, right, bottom, color);
    }

    public void drawString(Font font, String text, int x, int y, int color, boolean dropShadow) {
        graphics.drawString(font, text, x, y, color, dropShadow);
    }

    public void renderItem(ItemStack stack, int x, int y) {
        graphics.renderItem(stack, x, y);
    }

    public void renderItemDecorations(Font font, ItemStack stack, int x, int y) {
        graphics.renderItemDecorations(font, stack, x, y);
    }
}
