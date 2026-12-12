import { Controller } from "@hotwired/stimulus";

export default class extends Controller {
    static targets = ["older", "newer"];

    // Links and swipes both end in a normal document navigation.
    turn({ viewTransition, activation }) {
        if (!viewTransition) return;

        const url = activation?.entry?.url;
        const card = this.element.querySelector(".fact__card");
        const link = [...this.olderTargets, ...this.newerTargets].find(
            (target) => target.href === url,
        );

        // Avoid moving a clipped page across the screen or replaying history.
        if (
            !card ||
            !link ||
            activation.navigationType !== "push" ||
            card.getBoundingClientRect().top < -80
        ) {
            viewTransition.skipTransition();
            return;
        }

        this.element.dataset.turn = link.dataset.factNavigationTarget;
        // Clear the outgoing name before a back/forward cache restore.
        viewTransition.finished.finally(() => {
            delete this.element.dataset.turn;
        });
    }

    older() {
        if (this.hasOlderTarget) this.olderTarget.click();
    }

    newer() {
        if (this.hasNewerTarget) this.newerTarget.click();
    }
}
