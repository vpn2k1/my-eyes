import 'dart:async';

import 'package:flutter/foundation.dart';
import 'package:google_mobile_ads/google_mobile_ads.dart';

/// AdMob setup. Disabled until [init] runs, so tests never touch the plugin.
class Ads {
  Ads._();

  static final enabled = ValueNotifier<bool>(false);
  static bool privacyOptionsRequired = false;

  // Release builds default to the real units; debug/profile use Google's
  // sample units so development never sends live ad requests. Override with
  // --dart-define=ADMOB_BANNER_ANDROID=... / ADMOB_BANNER_IOS=...
  static const _androidBanner = String.fromEnvironment(
    'ADMOB_BANNER_ANDROID',
    defaultValue: kReleaseMode
        ? 'ca-app-pub-6166003229705732/9540515805'
        : 'ca-app-pub-3940256099942544/6300978111',
  );
  static const _iosBanner = String.fromEnvironment(
    'ADMOB_BANNER_IOS',
    defaultValue: kReleaseMode
        ? 'ca-app-pub-6166003229705732/3209097088'
        : 'ca-app-pub-3940256099942544/2934735716',
  );

  static String get bannerUnitId =>
      defaultTargetPlatform == TargetPlatform.iOS ? _iosBanner : _androidBanner;

  static bool get _supported =>
      !kIsWeb &&
      (defaultTargetPlatform == TargetPlatform.android ||
          defaultTargetPlatform == TargetPlatform.iOS);

  /// Asks for consent (UMP) when the region requires it, then starts the SDK.
  /// Any failure leaves ads off and the app unaffected.
  static Future<void> init() async {
    if (!_supported) return;
    try {
      final updated = Completer<void>();
      ConsentInformation.instance.requestConsentInfoUpdate(
        ConsentRequestParameters(),
        updated.complete,
        (error) => updated.completeError(error.message),
      );
      await updated.future;
      await ConsentForm.loadAndShowConsentFormIfRequired((_) {});
      privacyOptionsRequired =
          await ConsentInformation.instance
              .getPrivacyOptionsRequirementStatus() ==
          PrivacyOptionsRequirementStatus.required;
      if (!await ConsentInformation.instance.canRequestAds()) return;
      await MobileAds.instance.initialize();
      enabled.value = true;
    } catch (_) {
      // Offline or consent unavailable: stay ad-free this session.
    }
  }

  static Future<void> showPrivacyOptions() =>
      ConsentForm.showPrivacyOptionsForm((_) {});
}
