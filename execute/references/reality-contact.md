# When the obvious check would pass the wrong fix

Trace the affected use back to the controlling decision. Where could a fresh read show the new value while a consumer still uses a copy? Cross the change boundary with work already in flight, not just a clean start.

Try the nearest legitimate exception. Would the same fix overwrite a deliberate choice as well as an inherited default? Check the actual consequence through each affected route within scope. State exactly where observation stopped; don't claim the downstream effect from upstream success.
