Feature: Property lifecycle management
  As a real estate agent
  I want to manage properties through their complete lifecycle
  So that I can accurately track their status from discovery to sale

  Scenario: Place a property under mandate
    Given a property in "discovery" status
    When the agent places the property under mandate with price 300000
    Then the property status is "on-mandate"
    And the mandate is recorded with official price 300000

  Scenario: Mark an on-mandate property as on-promise
    Given a property in "on-mandate" status
    When the agent marks the property as on-promise with sale price 280000
    Then the property status is "on-promise"
    And a transaction is created with status "created"
    And the transaction sale price is 280000

  Scenario: Cannot mark a discovery property as on-promise
    Given a property in "discovery" status
    When the agent tries to mark the property as on-promise with sale price 280000
    Then an "InvalidStatusTransitionError" is raised
    And the property status remains "discovery"

  Scenario: Mark an on-promise property as sold
    Given a property in "on-promise" status with an active transaction
    When the agent marks the property as sold
    Then the property status is "sold"

  Scenario: Cannot sell a property without an active transaction
    Given a property in "on-promise" status without a transaction
    When the agent tries to mark the property as sold
    Then a "TransactionNotFoundError" is raised

  Scenario: Revert a sold property back to on-promise
    Given a property in "sold" status with a validated transaction
    When the agent reverts the property to on-promise
    Then the property status is "on-promise"
    And the transaction is canceled

  Scenario: Revert an on-promise property back to on-mandate
    Given a property in "on-promise" status with an active transaction
    When the agent reverts the property to on-mandate
    Then the property status is "on-mandate"
    And the transaction is canceled
