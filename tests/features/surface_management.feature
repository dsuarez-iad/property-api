Feature: Property surface management
  As a real estate agent
  I want to manage the surface areas of a property
  So that buyers can accurately assess its size

  Scenario: Get surface when none exists
    Given a property without a surface
    When the agent retrieves the property surface
    Then an empty surface is returned for the property

  Scenario: Create a surface for a property (PUT)
    Given a property without a surface
    When the agent sets the surface with living area "80.5"
    Then the surface is saved with living area "80.5"

  Scenario: Replace an existing surface (PUT)
    Given a property with an existing surface with living area "80.5"
    When the agent sets the surface with plot area "200.0"
    Then the surface plot area is "200.0"
    And the surface living area is empty

  Scenario: Partially update a surface (PATCH)
    Given a property with an existing surface with living area "80.5"
    When the agent patches the surface living area to "90.0"
    Then the surface living area is "90.0"

  Scenario: Reject a negative area value
    Given a property without a surface
    When the agent tries to set a surface with living area "-5.0"
    Then an "InvalidEnumValueError" is raised
