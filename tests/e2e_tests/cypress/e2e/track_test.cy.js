// track.js turns clicks on [data-track] into platzky:track events. The test page holds
// the markup inside an [html] block, which survives STRIP_CONTENT_HTML.
describe('Track events', () => {
  beforeEach(() => {
    cy.visit('/blog/page/track');
    cy.document().then((doc) => {
      const events = [];
      doc.addEventListener('platzky:track', (e) => events.push(e.detail));
      cy.wrap(events).as('events');
    });
  });

  it('dispatches only for the tracked element, with name and camelCase props', () => {
    cy.get('#untracked').click();
    cy.get('#tracked-child').click();
    cy.get('@events').should('deep.equal', [
      { name: 'signup_click', props: { source: 'footer', buttonColor: 'green' } },
    ]);
  });

  it('still delivers when app code stops propagation of the click', () => {
    cy.get('#stopped').then(($el) => {
      $el[0].addEventListener('click', (e) => e.stopPropagation());
    });
    cy.get('#stopped').click();
    cy.get('@events').should('deep.equal', [{ name: 'stopped', props: {} }]);
  });
});
