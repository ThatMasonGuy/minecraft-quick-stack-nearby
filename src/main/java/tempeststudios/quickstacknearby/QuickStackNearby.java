package tempeststudios.quickstacknearby;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public final class QuickStackNearby {
    public static final String MOD_ID = "quick-stack-nearby";
    public static final Logger LOGGER = LoggerFactory.getLogger(MOD_ID);

    private QuickStackNearby() {
    }

    public static void initialize() {
        QuickStackServerConfig.getInstance();
        LOGGER.info("Quick Stack Nearby initialized.");
    }
}
