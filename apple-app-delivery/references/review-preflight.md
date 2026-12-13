# Review preflight

Run this screen while a design can still change and revisit affected rows before submission. Record each applicable decision, implementation evidence and open question. Check the current guidance for the launch storefronts and business model. The account holder owns the final declarations. [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)

| Trigger | Design decision and verification |
| --- | --- |
| Every app, particularly a web wrapper | Explain the lasting user value and demonstrate the completed workflow. For a native submission, assess minimum functionality under 4.2 before investing in a wrapper. |
| Digital unlocks, subscriptions or purchases | Check 3.1 and storefront-specific terms and exceptions. If in-app purchase applies, design the StoreKit flow, entitlement persistence, cancellation and restoration for restorable purchases. Test with Apple's sandbox. A paid app download is a separate pricing choice. |
| The app supports account creation | Provide initiation of account deletion inside the app where required. Trace deletion of associated data, retention exceptions and confirmation. Exercise it with a disposable account. |
| Third-party or social login for the primary account | Evaluate 4.8 exceptions and equivalent login requirements. Assess Sign in with Apple as an option and test the chosen flow, including hidden email when applicable. |
| Sensitive permissions or SDKs | Inventory purpose strings, denial paths, SDK behavior, required-reason APIs and applicable privacy manifests/signatures. Compare observed collection and tracking with App Privacy answers and the public policy. |
| Third-party content, minors, regulated use or international sales | Verify licenses for code, fonts, sample media and content. Identify region- and audience-specific restrictions with the owner before choosing territories or making claims. |
| A reviewer needs a login, accessory, outside service, or unusual hardware | Give reproducible steps, access to a working demo and any lawful sample data. Where the feature is hard to reproduce, prepare a short recording of the submitted build running on a physical device and interacting with the accessory. Follow any specific Apple request. Verify reviewers can open the material without a personal account. |

For unresolved items, identify which milestone is affected. A missing vendor retention answer can hold a public disclosure while local work proceeds. Make a separate assessment for any external test handling real user data. [Apple privacy manifests](https://developer.apple.com/documentation/bundleresources/privacy-manifest-files) · [App Privacy details](https://developer.apple.com/app-store/app-privacy-details/)
