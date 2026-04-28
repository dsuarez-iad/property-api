Feature: Property location management
  As a real estate agent
  I want to manage the address of a property
  So that buyers and sellers can accurately locate it

  Scenario: Retrieve a location that does not exist yet
    Given a property without a location
    When the agent retrieves the property location
    Then a location not found error is raised

  Scenario: Create a location for a property (PUT)
    Given a property without a location
    When the agent sets the location with street "Rue de la Paix", postal code "75001", city "Paris", country "France", country code "FR"
    Then the location is saved with street "Rue de la Paix" and city "Paris"

  Scenario: Replace an existing location (PUT)
    Given a property with an existing location in "Paris"
    When the agent sets the location with street "Cours Mirabeau", postal code "13100", city "Aix-en-Provence", country "France", country code "FR"
    Then the location is saved with street "Cours Mirabeau" and city "Aix-en-Provence"

  Scenario: Partially update a location (PATCH)
    Given a property with an existing location in "Paris"
    When the agent patches the location city to "Lyon"
    Then the location city is "Lyon"
    And the street name is preserved

  Scenario: Reject an invalid French postal code
    Given a property without a location
    When the agent sets the location with street "Rue Test", postal code "7500", city "Paris", country "France", country code "FR"
    Then an "InvalidPostalCodeError" is raised

  Scenario: Accept a valid Spanish postal code
    Given a property without a location
    When the agent sets the location with street "Calle Mayor", postal code "28001", city "Madrid", country "Spain", country code "ES"
    Then the location is saved with street "Calle Mayor" and city "Madrid"
