package tempeststudios.quickstacknearby.smoke;

import net.minecraft.world.CompoundContainer;
import net.minecraft.world.SimpleContainer;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import tempeststudios.quickstacknearby.QuickStackRequestPayload;

import java.util.List;

import static tempeststudios.quickstacknearby.QuickStackMoveEngine.*;

public final class MoveChecks {
    private MoveChecks() {
    }

    public static SelfTestResult runSelfTest() {
        SimpleContainer source = new SimpleContainer(36);
        source.setItem(9, new ItemStack(Items.COBBLESTONE, 32));
        source.setItem(10, new ItemStack(Items.DIRT, 16));
        source.setItem(11, new ItemStack(Items.STICK, 8));

        SimpleContainer stoneChest = new SimpleContainer(9);
        stoneChest.setItem(0, new ItemStack(Items.COBBLESTONE, 40));

        SimpleContainer dirtChest = new SimpleContainer(9);
        dirtChest.setItem(0, new ItemStack(Items.DIRT, 60));

        SimpleContainer emptyChest = new SimpleContainer(9);

        Result result = moveMatchingItems(
                source,
                9,
                36,
                List.of(
                        Target.fromCurrentContents(stoneChest),
                        Target.fromCurrentContents(dirtChest),
                        Target.fromCurrentContents(emptyChest)
                )
        );

        boolean passed = result.itemsMoved() == 48
                && result.sourceStacksTouched() == 2
                && result.targetContainersTouched() == 2
                && source.getItem(9).isEmpty()
                && source.getItem(10).isEmpty()
                && source.getItem(11).getCount() == 8
                && stoneChest.getItem(0).getCount() == 64
                && stoneChest.getItem(1).getCount() == 8
                && dirtChest.getItem(0).getCount() == 64
                && dirtChest.getItem(1).getCount() == 12
                && emptyChest.isEmpty();

        return new SelfTestResult(passed && runSourceRulesSelfTest() && runCompoundContainerSelfTest()
                && runCapacityAndIdempotencySelfTest(), result);
    }

    private static boolean runSourceRulesSelfTest() {
        SimpleContainer source = new SimpleContainer(36);
        source.setItem(9, new ItemStack(Items.COBBLESTONE, 32));
        source.setItem(10, new ItemStack(Items.DIRT, 16));

        SimpleContainer stoneChest = new SimpleContainer(9);
        stoneChest.setItem(0, new ItemStack(Items.COBBLESTONE, 40));

        SimpleContainer dirtChest = new SimpleContainer(9);
        dirtChest.setItem(0, new ItemStack(Items.DIRT, 40));

        Result result = moveMatchingItems(
                source,
                9,
                36,
                List.of(
                        Target.fromCurrentContents(stoneChest),
                        Target.fromCurrentContents(dirtChest)
                ),
                SourceRules.fromPayloadRules(List.of(
                        new QuickStackRequestPayload.SlotRule(9, false, 4),
                        new QuickStackRequestPayload.SlotRule(10, true, 0)
                ))
        );

        return result.itemsMoved() == 28
                && result.sourceStacksTouched() == 1
                && result.targetContainersTouched() == 1
                && source.getItem(9).getCount() == 4
                && source.getItem(10).getCount() == 16
                && stoneChest.getItem(0).getCount() == 64
                && stoneChest.getItem(1).getCount() == 4
                && dirtChest.getItem(0).getCount() == 40;
    }

    private static boolean runCompoundContainerSelfTest() {
        SimpleContainer source = new SimpleContainer(36);
        source.setItem(9, new ItemStack(Items.COBBLESTONE, 32));

        SimpleContainer leftChest = new SimpleContainer(27);
        for (int slot = 0; slot < leftChest.getContainerSize(); slot++) {
            leftChest.setItem(slot, new ItemStack(Items.COBBLESTONE, 64));
        }
        SimpleContainer rightChest = new SimpleContainer(27);
        CompoundContainer doubleChest = new CompoundContainer(leftChest, rightChest);

        Result result = moveMatchingItems(
                source,
                9,
                36,
                List.of(Target.fromCurrentContents(doubleChest))
        );

        return result.itemsMoved() == 32
                && result.sourceStacksTouched() == 1
                && result.targetContainersTouched() == 1
                && source.getItem(9).isEmpty()
                && leftChest.getItem(leftChest.getContainerSize() - 1).getCount() == 64
                && rightChest.getItem(0).getCount() == 32;
    }

    private static boolean runCapacityAndIdempotencySelfTest() {
        SimpleContainer source = new SimpleContainer(36);
        source.setItem(0, new ItemStack(Items.COBBLESTONE, 5)); // hotbar must stay untouched
        source.setItem(9, new ItemStack(Items.COBBLESTONE, 12));
        source.setItem(10, new ItemStack(Items.STICK, 5)); // unmatched type must stay untouched
        SimpleContainer target = new SimpleContainer(2);
        target.setItem(0, new ItemStack(Items.COBBLESTONE, 60));
        target.setItem(1, new ItemStack(Items.DIRT, 64));
        List<Target> targets = List.of(Target.fromCurrentContents(target));

        Result first = moveMatchingItems(source, 9, 36, targets);
        Result repeated = moveMatchingItems(source, 9, 36, targets);

        return first.itemsMoved() == 4
                && first.sourceStacksTouched() == 1
                && first.targetContainersTouched() == 1
                && repeated.equals(Result.empty())
                && source.getItem(0).getCount() == 5
                && source.getItem(9).getCount() == 8
                && source.getItem(10).getCount() == 5
                && target.getItem(0).getCount() == 64
                && target.getItem(1).getCount() == 64;
    }

    public record SelfTestResult(boolean passed, Result result) {
    }
}
