import java.time.LocalDate;

public class TreeSighting extends Sighting {
    private double heightM;

    public TreeSighting(String species, int count, LocalDate when, double heightM) {
        this(species, count, when, heightM, "");
    }

    public TreeSighting(String species, int count, LocalDate when, double heightM, String notes) {
        super(species, count, when, notes);
        this.heightM = heightM;
    }

    public String describe() {
        return String.format("%dx %s, %.1fm tall, on %s", count, species, heightM, when);
    }
}
