@accounts
Feature: Accounts

  @smoke
  Scenario: Sign in
    When I sign in as "ada@example.com" with "correct-horse"
    Then I am signed in

  Scenario: Wrong password
    When I sign in as "ada@example.com" with "wrong"
    Then I see "wrong email or password"
