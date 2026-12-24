import { Controller } from "@hotwired/stimulus";

export default class extends Controller {
    static targets = ["destination"];

    beforeSwap({ detail }) {
        // Check focus while the element that initiated the request still exists.
        this.previous =
            detail.shouldSwap &&
            detail.requestConfig.elt === document.activeElement
                ? new Set(this.destinationTargets)
                : null;
    }

    afterSwap() {
        const previous = this.previous;
        this.previous = null;
        if (!previous) return;

        this.destinationTargets
            .find((element) => !previous.has(element))
            ?.focus();
    }
}
