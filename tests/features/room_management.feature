Feature: Property room management
  As a real estate agent
  I want to manage the rooms of a property
  So that buyers can understand the property layout

  Scenario: List rooms when property has none
    Given a property without any rooms
    When the agent lists the rooms
    Then an empty list of rooms is returned

  Scenario: Add a room to a property
    Given a property without any rooms
    When the agent adds a room of type "bedroom" with denomination "Master bedroom"
    Then the property has 1 room
    And the room has denomination "Master bedroom"

  Scenario: Add multiple rooms
    Given a property without any rooms
    When the agent adds a room of type "bedroom" with denomination "Bedroom 1"
    And the agent adds a room of type "kitchen" with denomination "Kitchen"
    Then the property has 2 rooms

  Scenario: Update a room
    Given a property with a room of type "bedroom"
    When the agent patches the room denomination to "Guest bedroom"
    Then the room denomination is "Guest bedroom"
    And the room type is still "bedroom"

  Scenario: Delete a room
    Given a property with a room of type "bedroom"
    When the agent deletes the room
    Then the property has 0 rooms

  Scenario: Reject an invalid room type
    Given a property without any rooms
    When the agent tries to add a room with invalid type "invalid-type"
    Then an "InvalidEnumValueError" is raised
