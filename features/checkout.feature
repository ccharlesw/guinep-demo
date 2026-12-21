@checkout
Feature: Checkout
  Shoppers can pay for what is in their basket.

  @smoke
  Scenario: Pay by card
    Given a basket with 2 "tea"
    When I pay by "card"
    Then I see a receipt

  Scenario: Pay with a voucher code
    Given a basket with 2 "mug"
    And the voucher "WELCOME10"
    When I pay by "card"
    Then the total paid is 14.40

  Scenario Outline: Payment methods
    Given a basket with 1 "tea"
    When I pay by "<method>"
    Then I see a receipt

    Examples:
      | method  |
      | card    |
      | paypal  |

  Scenario: Pay with a gift card
    Given a basket with 1 "tea"
    When I pay by "gift card"
    Then I see a receipt
