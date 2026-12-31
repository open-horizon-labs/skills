# Could the comparison be fooling us?

Suppose a new search index halves query time. The old index ran first on a cold machine; the new one got warm filesystem caches. How much of the gain would the old index show on a second run?

Look for a comparison that separates the explanations. Alternating versions under matched load can expose time trends. If warming carries over between runs, use isolated starts and compare cold and warm behavior separately. Does the effect disappear when the change is reversed? A query that bypasses the index should give a useful control unless the index also affects shared resources.

Follow a request from submission to visible results. Where does the timer start and stop? If it excludes queueing, or timeouts vanish from the sample, faster reported queries can coexist with worse waits. Check that the versions return equally useful results. A faster lookup can be real even when the claim about users remains unproven.

The same trap occurs when a new lesson is judged only by scores among finishers. Compare who started, who left and who attempted an unfamiliar task. Repeated answers from one learner aren’t independent learners. Changes in prior experience or access to help could explain a difference between cohorts.

Compare the original prediction and stopping rule with the analysis actually reported. Was the winning measure chosen after seeing the results? How large is the effect against ordinary variation and the smallest improvement worth the cost? Preserve a promising observation as such when the design can’t establish its cause.
