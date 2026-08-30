# Part B

1. In Sighting, make the fields private or protected and add getters. Then answer in ANSWERS.md: what did
    `private` buy you that Python's `_sightings` naming convention did not?
    
   * The Java approach is a defensive approach because it prevents the errors before they can happen. 
   Python trusts the developers will follow some kind of convention, but Java enforces the rule. 
   Java's private access modifier prevents other classes from accessing the fields instead of just suggesting it like Python's _sightings naming convention.
   
   * Python _sightings = Don't touch this directly.
   
   * Java private = CANNOT access this directly from outside the class.

2. FieldNotebook must compose its list, not inherit it. Then write two sentences on what would go wrong if
   FieldNotebook extends ArrayList<Sighting>. Be specific, name a method that would become available and
   should not be.

    * If FieldNotebook extended the ArrayList, it would inherit methods like addAll and remove.
    This would break the contract of FieldNotebook because Sightings could be added or removed without regards to its rules.

3. Add a describeAll() method to FieldNotebook that loops over List<Sighting> calling describe(). One call
   site, three different outputs. In ANSWERS.md, name the mechanism that makes that work and explain where
   the decision is made (compile time or run time?).
    
    * The mechanisms that make this work are composition and delegation.
      FieldNotebook contains a list of Sightings and delegates describe() to each Sighting.
      The decision is made in compile time because Java statically types during compile.

4. Add a second implementer of Describable that is not a Sighting — e.g. a WeatherNote. Add it to
   describeAll()'s handling without changing Sighting at all. This is the moment "program to an interface"
   stops being a slogan.

   * We should have programmed to the Describable interface for all things in FieldNotebook.
      Becacause we didn't do this, we coupled FieldNotebook to Sightings, which made it difficult to add the WeatherNote
      as another Observable. A bit messy to go through all our code and fix things at this point.

# Part C Reflection: 

5. C4 took you far more Java than Python. Was the extra verbosity buying
   you anything at all, or was it pure cost?

   * The extra verbosity is mostly a cost because Python can do the same thing in a much more condensed
   and readable way. For the simple task, all the extra detail that Java's language design
   requires doesn't buy much. Java makes the types and each step of the process extremely clear,
   so this can be helpful for larger programs.


# PART D - The Design Smell Hunt
   
   * FieldNotebook class, getSightings() method

   * What Breaks when the Program Grows: More parts of the program will
   work with the sightings, and they can eventually start to change the list directly.
   Data can be changed or deleted without the FieldNotebook being able to control it.

   * Fix: FieldNotebook needs to stay in control of its sightings.
   I believe I could change getSightings() so other parts of the program are
   not able to directly change the original list. Separate methods used for actions
   such as removing a sighting would help keep the list under FieldNotebook's control.
