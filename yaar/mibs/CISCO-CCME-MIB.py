# SNMP MIB module (CISCO-CCME-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CCME-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:09:09 2026
# On host DESKTOP-8D68KPO platform Windows version 11 by user carso
# Using Python version 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)]

if 'mibBuilder' not in globals():
    import sys

    sys.stderr.write(__doc__)
    sys.exit(1)

# Import base ASN.1 objects even if this MIB does not use it

(Integer,
 OctetString,
 ObjectIdentifier) = mibBuilder.importSymbols(
    "ASN1",
    "Integer",
    "OctetString",
    "ObjectIdentifier")

(NamedValues,) = mibBuilder.importSymbols(
    "ASN1-ENUMERATION",
    "NamedValues")
(ConstraintsIntersection,
 ConstraintsUnion,
 SingleValueConstraint,
 ValueRangeConstraint,
 ValueSizeConstraint) = mibBuilder.importSymbols(
    "ASN1-REFINEMENT",
    "ConstraintsIntersection",
    "ConstraintsUnion",
    "SingleValueConstraint",
    "ValueRangeConstraint",
    "ValueSizeConstraint")

# Import SMI symbols from the MIBs this MIB depends on

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(InetAddress,
 InetAddressType,
 InetPortNumber) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType",
    "InetPortNumber")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

(Bits,
 Counter32,
 Counter64,
 Gauge32,
 Integer32,
 IpAddress,
 ModuleIdentity,
 MibIdentifier,
 NotificationType,
 ObjectIdentity,
 MibScalar,
 MibTable,
 MibTableRow,
 MibTableColumn,
 TimeTicks,
 Unsigned32,
 iso) = mibBuilder.importSymbols(
    "SNMPv2-SMI",
    "Bits",
    "Counter32",
    "Counter64",
    "Gauge32",
    "Integer32",
    "IpAddress",
    "ModuleIdentity",
    "MibIdentifier",
    "NotificationType",
    "ObjectIdentity",
    "MibScalar",
    "MibTable",
    "MibTableRow",
    "MibTableColumn",
    "TimeTicks",
    "Unsigned32",
    "iso")

(DisplayString,
 MacAddress,
 PhysAddress,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoCcmeMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 439)
)
if mibBuilder.loadTexts:
    ciscoCcmeMIB.setRevisions(
        ("2010-10-13 00:00",
         "2010-04-01 00:00",
         "2005-05-31 00:00")
    )
if mibBuilder.loadTexts:
    ciscoCcmeMIB.setLastUpdated("201010130000Z")
if mibBuilder.loadTexts:
    ciscoCcmeMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCcmeMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ccme-srst@cisco.com")
if mibBuilder.loadTexts:
    ciscoCcmeMIB.setDescription("This MIB allows management of Cisco CallManager Express (CCME) feature in Cisco IOS. CCME is optional software feature that enables Cisco routers to deliver Key System or Hybrid PBX functionality for enterprise branch offices or small businesses.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CcmeDigitPatternString(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(32, 32),
    )

    if mibBuilder.loadTexts:
        description = "A E.164 address string limited to the character set '0123456789*#.+ABCDT'. An address of length zero indicates that no address is specified."


class CcmeNightServiceCodeString(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(16, 16),
    )

    if mibBuilder.loadTexts:
        description = "A code string limited to character set '0123456789*' This code begins with first character as * (asteric) and followed by at least one digit. Example - *9234 Users enters at an IP phone to disable or enable night service."


# MIB Managed Objects in the order of their OIDs

_CiscoCcmeMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoCcmeMIBNotifs = _CiscoCcmeMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 0)
)
_CcmeMIBNotifications_ObjectIdentity = ObjectIdentity
ccmeMIBNotifications = _CcmeMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 0, 0)
)
_CiscoCcmeMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCcmeMIBObjects = _CiscoCcmeMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1)
)
_CcmeConfig_ObjectIdentity = ObjectIdentity
ccmeConfig = _CcmeConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1)
)
_CcmeEnabled_Type = TruthValue
_CcmeEnabled_Object = MibScalar
ccmeEnabled = _CcmeEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 1),
    _CcmeEnabled_Type()
)
ccmeEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEnabled.setDescription("Indicates whether the Cisco CallManager Express feature is enabled on the device. 'true' means that the CCME feature is enabled on this device. 'false' means that the CCME feature is disabled.")
_CcmeVersion_Type = SnmpAdminString
_CcmeVersion_Object = MibScalar
ccmeVersion = _CcmeVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 2),
    _CcmeVersion_Type()
)
ccmeVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeVersion.setStatus("current")
if mibBuilder.loadTexts:
    ccmeVersion.setDescription("The version of Cisco CallManager Express on the device.")
_CcmeIPAddressType_Type = InetAddressType
_CcmeIPAddressType_Object = MibScalar
ccmeIPAddressType = _CcmeIPAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 3),
    _CcmeIPAddressType_Type()
)
ccmeIPAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeIPAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ccmeIPAddressType.setDescription("Address type of ccmeIPAddress. Only IPv4 and IPv6 addresses are expected.")
_CcmeIPAddress_Type = InetAddress
_CcmeIPAddress_Object = MibScalar
ccmeIPAddress = _CcmeIPAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 4),
    _CcmeIPAddress_Type()
)
ccmeIPAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeIPAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccmeIPAddress.setDescription("Indicates the IP address through which the IP phones communicate with CCME. The type of this address is determined by the value of the ccmeSysIPAddressType object. This IP address is usually the IP address bound to the Ethernet port on the gateway to which the phones are connected.")


class _CcmePortNumber_Type(InetPortNumber):
    """Custom type ccmePortNumber based on InetPortNumber"""
    defaultValue = 2000

    subtypeSpec = InetPortNumber.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(2000, 9999),
    )


_CcmePortNumber_Type.__name__ = "InetPortNumber"
_CcmePortNumber_Object = MibScalar
ccmePortNumber = _CcmePortNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 5),
    _CcmePortNumber_Type()
)
ccmePortNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmePortNumber.setStatus("current")
if mibBuilder.loadTexts:
    ccmePortNumber.setDescription("This object indicates the TCP port number to use for Skinny Client Control Protocol (SCCP). This port also indicates through which IP phones communicate with this device.")


class _CcmeMaxEphones_Type(Integer32):
    """Custom type ccmeMaxEphones based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 120),
    )


_CcmeMaxEphones_Type.__name__ = "Integer32"
_CcmeMaxEphones_Object = MibScalar
ccmeMaxEphones = _CcmeMaxEphones_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 6),
    _CcmeMaxEphones_Type()
)
ccmeMaxEphones.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeMaxEphones.setStatus("current")
if mibBuilder.loadTexts:
    ccmeMaxEphones.setDescription("Maximum number of IP phones allowed by the configuration for the Cisco CallManager Express on the device. Maximum permissible range is IOS version and platform dependent. A value of zero indicates no IP phones are permitted to register to this device.")


class _CcmeMaxDirectoryNumber_Type(Integer32):
    """Custom type ccmeMaxDirectoryNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 288),
    )


_CcmeMaxDirectoryNumber_Type.__name__ = "Integer32"
_CcmeMaxDirectoryNumber_Object = MibScalar
ccmeMaxDirectoryNumber = _CcmeMaxDirectoryNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 7),
    _CcmeMaxDirectoryNumber_Type()
)
ccmeMaxDirectoryNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeMaxDirectoryNumber.setStatus("current")
if mibBuilder.loadTexts:
    ccmeMaxDirectoryNumber.setDescription("This object indicates the maximum number of IP phones extensions (ephone-dns) or directory numbers supported by this device. Maximum permissible range is IOS version and platform dependent. A value of zero indicates no IP phones extensions could be created.")


class _CcmeMaxConferences_Type(Integer32):
    """Custom type ccmeMaxConferences based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16),
    )


_CcmeMaxConferences_Type.__name__ = "Integer32"
_CcmeMaxConferences_Object = MibScalar
ccmeMaxConferences = _CcmeMaxConferences_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 8),
    _CcmeMaxConferences_Type()
)
ccmeMaxConferences.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeMaxConferences.setStatus("current")
if mibBuilder.loadTexts:
    ccmeMaxConferences.setDescription("Maximum number of simultaneous three-party conferences supported by the Cisco CallManager Express on the device. Range is IOS version and platform dependent. With CCME Version 3.1, the following are the maximum values for each platform - Cisco 1750, Cisco 1751, Cisco 2600, Cisco 3640 - 8 conferences. Cisco 3660, Cisco 3725, Cisco 3745 - 16 conferences. Default is half the maximum number of simultaneous three-party conferences for each platform. A value of zero indicates no three-party conferences allowed on this device.")


class _CcmeMaxRedirect_Type(Integer32):
    """Custom type ccmeMaxRedirect based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 20),
    )


_CcmeMaxRedirect_Type.__name__ = "Integer32"
_CcmeMaxRedirect_Object = MibScalar
ccmeMaxRedirect = _CcmeMaxRedirect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 9),
    _CcmeMaxRedirect_Type()
)
ccmeMaxRedirect.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeMaxRedirect.setStatus("current")
if mibBuilder.loadTexts:
    ccmeMaxRedirect.setDescription("Indicates the maximum number of times that a call can be redirected by call forwarding or transfer within this device.")


class _CcmeScriptName_Type(SnmpAdminString):
    """Custom type ccmeScriptName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CcmeScriptName_Type.__name__ = "SnmpAdminString"
_CcmeScriptName_Object = MibScalar
ccmeScriptName = _CcmeScriptName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 10),
    _CcmeScriptName_Type()
)
ccmeScriptName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeScriptName.setStatus("current")
if mibBuilder.loadTexts:
    ccmeScriptName.setDescription("This object indicates the session-level IVR application script in Tool Command Language (TCL) for all extensions (ephone-dns) in CCME system. By default no application script is selected for all extensions and the object length in this case will return a zero length string.")


class _CcmeVoiceMailNumber_Type(SnmpAdminString):
    """Custom type ccmeVoiceMailNumber based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CcmeVoiceMailNumber_Type.__name__ = "SnmpAdminString"
_CcmeVoiceMailNumber_Object = MibScalar
ccmeVoiceMailNumber = _CcmeVoiceMailNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 11),
    _CcmeVoiceMailNumber_Type()
)
ccmeVoiceMailNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeVoiceMailNumber.setStatus("current")
if mibBuilder.loadTexts:
    ccmeVoiceMailNumber.setReference("ITU-T E.164, Q.931 chapter 4.5.10")
if mibBuilder.loadTexts:
    ccmeVoiceMailNumber.setDescription("This object indicates the E.164 phone number that is associated with a voice-mail (speed-dial) on this device. If voice-mail number is not configured, this object has a length of zero.")
_CcmeMwiRelay_Type = TruthValue
_CcmeMwiRelay_Object = MibScalar
ccmeMwiRelay = _CcmeMwiRelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 12),
    _CcmeMwiRelay_Type()
)
ccmeMwiRelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeMwiRelay.setStatus("current")
if mibBuilder.loadTexts:
    ccmeMwiRelay.setDescription("Indicates whether the device can relay message-waiting indication (MWI) notification to remote Cisco IP phones.")


class _CcmeMwiExpires_Type(Integer32):
    """Custom type ccmeMwiExpires based on Integer32"""
    defaultValue = 86400

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(600, 99999),
    )


_CcmeMwiExpires_Type.__name__ = "Integer32"
_CcmeMwiExpires_Object = MibScalar
ccmeMwiExpires = _CcmeMwiExpires_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 13),
    _CcmeMwiExpires_Type()
)
ccmeMwiExpires.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeMwiExpires.setStatus("current")
if mibBuilder.loadTexts:
    ccmeMwiExpires.setUnits("seconds")
if mibBuilder.loadTexts:
    ccmeMwiExpires.setDescription("Expiration time in seconds, for the registration of the message-waiting indication (MWI) client or server. Range is 600 to 99999.")


class _CcmeTransferSystem_Type(Integer32):
    """Custom type ccmeTransferSystem based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("blind", 1),
          ("localConsult", 2),
          ("fullBlind", 3),
          ("fullConsult", 4))
    )


_CcmeTransferSystem_Type.__name__ = "Integer32"
_CcmeTransferSystem_Object = MibScalar
ccmeTransferSystem = _CcmeTransferSystem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 14),
    _CcmeTransferSystem_Type()
)
ccmeTransferSystem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeTransferSystem.setStatus("current")
if mibBuilder.loadTexts:
    ccmeTransferSystem.setDescription("This object indicates the call transfer method for all configured Cisco IP phone extensions, that use the ITU-T H.450.2 standard. Call transfers that use the H.450.2 standard can be 'blind' or 'consultative'. A blind transfer is one in which the transferring extension connects the caller to a destination extension before ringback begins. A consultative transfer is one in which the transferring party either connects the caller to a ringing phone (ringback heard) or speaks with the third party before connecting the caller to the third party. blind - Calls are transferred without consultation using a single phone line and the Cisco proprietary method. localConsult - Calls are transferred with local consultation using the second phone line if available, or the calls fall back to blind for nonlocal consultation or transfer target. This mode is intended for use primarily in voice over Frame Relay networks. fullBlind - Calls are transferred without consultation using H.450.2 standard method. fullConsult - Calls are transferred using H.450.2 with consultation using the second phone line if available, or the calls fall back to fullBlind if the second line is unavailable.")


class _CcmeTimeFormat_Type(Integer32):
    """Custom type ccmeTimeFormat based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("twelve", 1),
          ("twentyfour", 2))
    )


_CcmeTimeFormat_Type.__name__ = "Integer32"
_CcmeTimeFormat_Object = MibScalar
ccmeTimeFormat = _CcmeTimeFormat_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 15),
    _CcmeTimeFormat_Type()
)
ccmeTimeFormat.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeTimeFormat.setStatus("current")
if mibBuilder.loadTexts:
    ccmeTimeFormat.setDescription("Time display format on Cisco IP phones in a Cisco CallManager Express system. twelve(1) - 12 hour clock. twentyfour(2) - 24 hour clock.")


class _CcmeDateFormat_Type(Integer32):
    """Custom type ccmeDateFormat based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("mmddyy", 1),
          ("ddmmyy", 2),
          ("yymmdd", 3),
          ("yyddmm", 4))
    )


_CcmeDateFormat_Type.__name__ = "Integer32"
_CcmeDateFormat_Object = MibScalar
ccmeDateFormat = _CcmeDateFormat_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 16),
    _CcmeDateFormat_Type()
)
ccmeDateFormat.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeDateFormat.setStatus("current")
if mibBuilder.loadTexts:
    ccmeDateFormat.setDescription("Indicates the date display format on Cisco IP phones in a Cisco CallManager Express system.")
_CcmeUrlforServicesBtn_Type = SnmpAdminString
_CcmeUrlforServicesBtn_Object = MibScalar
ccmeUrlforServicesBtn = _CcmeUrlforServicesBtn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 17),
    _CcmeUrlforServicesBtn_Type()
)
ccmeUrlforServicesBtn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeUrlforServicesBtn.setStatus("current")
if mibBuilder.loadTexts:
    ccmeUrlforServicesBtn.setDescription("This object indicates the URL information for the 'Services' button on the Cisco IP phone display. The Cisco IP Phone 7940 and Cisco IP phone 7960 can support four URL's in association with the four programmable feature buttons on those IP phones - Directories, Information, Messages and Services. The fifth button, Settings, is managed entirely by the phone. Operation of these services is determined by the Cisco IP phone capabilities and the content of the referenced URL.")
_CcmeUrlforDirectoriesBtn_Type = SnmpAdminString
_CcmeUrlforDirectoriesBtn_Object = MibScalar
ccmeUrlforDirectoriesBtn = _CcmeUrlforDirectoriesBtn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 18),
    _CcmeUrlforDirectoriesBtn_Type()
)
ccmeUrlforDirectoriesBtn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeUrlforDirectoriesBtn.setStatus("current")
if mibBuilder.loadTexts:
    ccmeUrlforDirectoriesBtn.setDescription("This object indicates the URL information for the 'Directories' button on the Cisco IP phone display. The Cisco IP Phone 7940 and Cisco IP phone 7960 can support four URL's in association with the four programmable feature buttons on those IP phones - Directories, Information, Messages and Services. The fifth button, Settings, is managed entirely by the phone. Operation of these services is determined by the Cisco IP phone capabilities and the content of the referenced URL.")
_CcmeMohFlashFile_Type = SnmpAdminString
_CcmeMohFlashFile_Object = MibScalar
ccmeMohFlashFile = _CcmeMohFlashFile_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 19),
    _CcmeMohFlashFile_Type()
)
ccmeMohFlashFile.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeMohFlashFile.setStatus("current")
if mibBuilder.loadTexts:
    ccmeMohFlashFile.setDescription("This object indicates the name of the audio file to use for the Music on hold (MOH) audio stream. Audio files that are used for MOH exist in the flash file system on the device. A MOH file can be .au or .wav file format. However, the file format must contain 8-bit 8-KHz data in a-law or mu-law. Maximum length of filename is 128 characters long. This object returns a zero length string if the MOH from flash is not configured on this router.")
_CcmeMohMulticastFromFlashEnabled_Type = TruthValue
_CcmeMohMulticastFromFlashEnabled_Object = MibScalar
ccmeMohMulticastFromFlashEnabled = _CcmeMohMulticastFromFlashEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 20),
    _CcmeMohMulticastFromFlashEnabled_Type()
)
ccmeMohMulticastFromFlashEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeMohMulticastFromFlashEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ccmeMohMulticastFromFlashEnabled.setDescription("Indicates whether music-on-hold (MOH) multicast from flash file source is enabled or disabled on this router. If ccmeMohFlashFile is zero length this object has no relevance.")
_CcmeMohFlashMulticastIPAddr_Type = InetAddress
_CcmeMohFlashMulticastIPAddr_Object = MibScalar
ccmeMohFlashMulticastIPAddr = _CcmeMohFlashMulticastIPAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 21),
    _CcmeMohFlashMulticastIPAddr_Type()
)
ccmeMohFlashMulticastIPAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeMohFlashMulticastIPAddr.setStatus("current")
if mibBuilder.loadTexts:
    ccmeMohFlashMulticastIPAddr.setDescription("This object indicates the destination IP address for multicast of the audio stream from Flash file, that is designated for MOH. If ccmeMohFlashFile is zero length this object has no relevance. Cisco IP phones don not support multicast at 224.x.x.x addresses.")
_CcmeMohFlashMulticastPortNum_Type = InetPortNumber
_CcmeMohFlashMulticastPortNum_Object = MibScalar
ccmeMohFlashMulticastPortNum = _CcmeMohFlashMulticastPortNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 22),
    _CcmeMohFlashMulticastPortNum_Type()
)
ccmeMohFlashMulticastPortNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeMohFlashMulticastPortNum.setStatus("current")
if mibBuilder.loadTexts:
    ccmeMohFlashMulticastPortNum.setDescription("This object indicates the media port for multicast of the audio stream from Flash file that is designated for MOH. This object has no relevance if ccmeMohMulticastFromFlash object is zero length.")
_CcmePhoneFirmwareTable_Object = MibTable
ccmePhoneFirmwareTable = _CcmePhoneFirmwareTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 23)
)
if mibBuilder.loadTexts:
    ccmePhoneFirmwareTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmePhoneFirmwareTable.setDescription("A list of firmware load configured for each IP Phone on this device.")
_CcmePhoneFirmwareEntry_Object = MibTableRow
ccmePhoneFirmwareEntry = _CcmePhoneFirmwareEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 23, 1)
)
ccmePhoneFirmwareEntry.setIndexNames(
    (0, "CISCO-CCME-MIB", "ccmePhoneFirmwareIndex"),
)
if mibBuilder.loadTexts:
    ccmePhoneFirmwareEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmePhoneFirmwareEntry.setDescription("Information on an Cisco IP phone type and its configured firmware load. There is an entry in this table for each IP Phone type firmware that is configured on this device.")


class _CcmePhoneFirmwareIndex_Type(Integer32):
    """Custom type ccmePhoneFirmwareIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CcmePhoneFirmwareIndex_Type.__name__ = "Integer32"
_CcmePhoneFirmwareIndex_Object = MibTableColumn
ccmePhoneFirmwareIndex = _CcmePhoneFirmwareIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 23, 1, 1),
    _CcmePhoneFirmwareIndex_Type()
)
ccmePhoneFirmwareIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmePhoneFirmwareIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmePhoneFirmwareIndex.setDescription("An arbitrary and unique index for this CcmePhoneFirmwareEntry.")
_CcmePhoneType_Type = SnmpAdminString
_CcmePhoneType_Object = MibTableColumn
ccmePhoneType = _CcmePhoneType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 23, 1, 2),
    _CcmePhoneType_Type()
)
ccmePhoneType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmePhoneType.setStatus("current")
if mibBuilder.loadTexts:
    ccmePhoneType.setDescription("Type or model of Cisco IP phone. Cisco IP Phone types are 7902, 7905, 7910, 7912, 7914, 7920, 7935, 7936, 7940, 7960, ATA-186, ATA-188")
_CcmePhoneFirmwareRev_Type = SnmpAdminString
_CcmePhoneFirmwareRev_Object = MibTableColumn
ccmePhoneFirmwareRev = _CcmePhoneFirmwareRev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 23, 1, 3),
    _CcmePhoneFirmwareRev_Type()
)
ccmePhoneFirmwareRev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmePhoneFirmwareRev.setStatus("current")
if mibBuilder.loadTexts:
    ccmePhoneFirmwareRev.setDescription("The vendor-specific firmware revision string configured for the Cisco IP phone on this device.")
_CcmeTransferPatternTable_Object = MibTable
ccmeTransferPatternTable = _CcmeTransferPatternTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 24)
)
if mibBuilder.loadTexts:
    ccmeTransferPatternTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmeTransferPatternTable.setDescription("A list of transfer patterns configured on this device.")
_CcmeTransferPatternEntry_Object = MibTableRow
ccmeTransferPatternEntry = _CcmeTransferPatternEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 24, 1)
)
ccmeTransferPatternEntry.setIndexNames(
    (0, "CISCO-CCME-MIB", "ccmeTransferPatternIndex"),
)
if mibBuilder.loadTexts:
    ccmeTransferPatternEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmeTransferPatternEntry.setDescription("Information on a transfer pattern configured. There is an entry in this table for each transfer pattern that is configured on this device.")


class _CcmeTransferPatternIndex_Type(Integer32):
    """Custom type ccmeTransferPatternIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_CcmeTransferPatternIndex_Type.__name__ = "Integer32"
_CcmeTransferPatternIndex_Object = MibTableColumn
ccmeTransferPatternIndex = _CcmeTransferPatternIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 24, 1, 1),
    _CcmeTransferPatternIndex_Type()
)
ccmeTransferPatternIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmeTransferPatternIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmeTransferPatternIndex.setDescription("An arbitrary and unique index for this CcmeTransferPatternEntry.")
_CcmeTransferPattern_Type = SnmpAdminString
_CcmeTransferPattern_Object = MibTableColumn
ccmeTransferPattern = _CcmeTransferPattern_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 24, 1, 2),
    _CcmeTransferPattern_Type()
)
ccmeTransferPattern.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeTransferPattern.setStatus("current")
if mibBuilder.loadTexts:
    ccmeTransferPattern.setDescription("String of digits for permitted call transfers.")


class _CcmeTransferPatternType_Type(Integer32):
    """Custom type ccmeTransferPatternType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("blind", 1),
          ("h4502", 2))
    )


_CcmeTransferPatternType_Type.__name__ = "Integer32"
_CcmeTransferPatternType_Object = MibTableColumn
ccmeTransferPatternType = _CcmeTransferPatternType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 24, 1, 3),
    _CcmeTransferPatternType_Type()
)
ccmeTransferPatternType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeTransferPatternType.setStatus("current")
if mibBuilder.loadTexts:
    ccmeTransferPatternType.setDescription("Indicates the pattern for call transfer. 'blind(1)' indicates blind transfer pattern. 'h4502(2)' indicates H.450.2 consultative call transfer.")
_CcmeWebGUIEditEnabled_Type = TruthValue
_CcmeWebGUIEditEnabled_Object = MibScalar
ccmeWebGUIEditEnabled = _CcmeWebGUIEditEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 25),
    _CcmeWebGUIEditEnabled_Type()
)
ccmeWebGUIEditEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeWebGUIEditEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ccmeWebGUIEditEnabled.setDescription("Indicates Cisco CallManager Express web-based Graphical User Interface (GUI) is allowed to add extensions (ephone-dns).")
_CcmeWebGUITimeEnabled_Type = TruthValue
_CcmeWebGUITimeEnabled_Object = MibScalar
ccmeWebGUITimeEnabled = _CcmeWebGUITimeEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 26),
    _CcmeWebGUITimeEnabled_Type()
)
ccmeWebGUITimeEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeWebGUITimeEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ccmeWebGUITimeEnabled.setDescription("Indicates Cisco CallManager Express web-based Graphical User Interface (GUI) is allowed to change or set time on this device.")
_CcmeAfterHrsBlockPatternTable_Object = MibTable
ccmeAfterHrsBlockPatternTable = _CcmeAfterHrsBlockPatternTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 27)
)
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockPatternTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockPatternTable.setDescription("A list of after hour block patterns configured on this device.")
_CcmeAfterHrsBlockPatternEntry_Object = MibTableRow
ccmeAfterHrsBlockPatternEntry = _CcmeAfterHrsBlockPatternEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 27, 1)
)
ccmeAfterHrsBlockPatternEntry.setIndexNames(
    (0, "CISCO-CCME-MIB", "ccmeAfterHrsBlockPatternTag"),
)
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockPatternEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockPatternEntry.setDescription("Information about a configured after hours block pattern. There is an entry in this table for each after hours block that is configured on this device.")


class _CcmeAfterHrsBlockPatternTag_Type(Integer32):
    """Custom type ccmeAfterHrsBlockPatternTag based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_CcmeAfterHrsBlockPatternTag_Type.__name__ = "Integer32"
_CcmeAfterHrsBlockPatternTag_Object = MibTableColumn
ccmeAfterHrsBlockPatternTag = _CcmeAfterHrsBlockPatternTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 27, 1, 1),
    _CcmeAfterHrsBlockPatternTag_Type()
)
ccmeAfterHrsBlockPatternTag.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockPatternTag.setStatus("current")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockPatternTag.setDescription("An unique identifier tag configured for a pattern.")
_CcmeAfterHrsBlockPattern_Type = CcmeDigitPatternString
_CcmeAfterHrsBlockPattern_Object = MibTableColumn
ccmeAfterHrsBlockPattern = _CcmeAfterHrsBlockPattern_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 27, 1, 2),
    _CcmeAfterHrsBlockPattern_Type()
)
ccmeAfterHrsBlockPattern.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockPattern.setStatus("current")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockPattern.setDescription("Indicates the configured string of outgoing call digits that will be matched for blocking call at specified after hours. Example - 9011")
_CcmeAfterHrsBlockPatternAllTime_Type = TruthValue
_CcmeAfterHrsBlockPatternAllTime_Object = MibTableColumn
ccmeAfterHrsBlockPatternAllTime = _CcmeAfterHrsBlockPatternAllTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 27, 1, 3),
    _CcmeAfterHrsBlockPatternAllTime_Type()
)
ccmeAfterHrsBlockPatternAllTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockPatternAllTime.setStatus("current")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockPatternAllTime.setDescription("Indicates whether after hours block pattern is applicable all time. 'true' means ccmeAfterHrsBlockPattern pattern will always be applied, 7 days a week, 24 hours a day. 'false' means ccmeAfterHrsBlockPattern pattern will be blocked during the days and dates defined by ccmeAfterHrsBlockDateTable and ccmeAfterHrsBlockDayTable objects.")
_CcmeAfterHrsBlockDateTable_Object = MibTable
ccmeAfterHrsBlockDateTable = _CcmeAfterHrsBlockDateTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 28)
)
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockDateTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockDateTable.setDescription("A list of recurring time period based on date during which outgoing calls that match defined block patterns are blocked on IP phones.")
_CcmeAfterHrsBlockDateEntry_Object = MibTableRow
ccmeAfterHrsBlockDateEntry = _CcmeAfterHrsBlockDateEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 28, 1)
)
ccmeAfterHrsBlockDateEntry.setIndexNames(
    (0, "CISCO-CCME-MIB", "ccmeAfterHrsBlockDateIndex"),
)
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockDateEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockDateEntry.setDescription("Information on a configured after hour block pattern date. There is an entry in this table for each entry that is configured on this device. An entry is deleted from this table once an after hour block configuration is removed from this device.")


class _CcmeAfterHrsBlockDateIndex_Type(Integer32):
    """Custom type ccmeAfterHrsBlockDateIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_CcmeAfterHrsBlockDateIndex_Type.__name__ = "Integer32"
_CcmeAfterHrsBlockDateIndex_Object = MibTableColumn
ccmeAfterHrsBlockDateIndex = _CcmeAfterHrsBlockDateIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 28, 1, 1),
    _CcmeAfterHrsBlockDateIndex_Type()
)
ccmeAfterHrsBlockDateIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockDateIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockDateIndex.setDescription("An arbitrary and unique index for this CcmeAfterHrsBlockDateEntry.")


class _CcmeAfterHrsBlockDateMonth_Type(Integer32):
    """Custom type ccmeAfterHrsBlockDateMonth based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12)
        )
    )
    namedValues = NamedValues(
        *(("jan", 1),
          ("feb", 2),
          ("mar", 3),
          ("apr", 4),
          ("may", 5),
          ("jun", 6),
          ("jul", 7),
          ("aug", 8),
          ("sep", 9),
          ("oct", 10),
          ("nov", 11),
          ("dec", 12))
    )


_CcmeAfterHrsBlockDateMonth_Type.__name__ = "Integer32"
_CcmeAfterHrsBlockDateMonth_Object = MibTableColumn
ccmeAfterHrsBlockDateMonth = _CcmeAfterHrsBlockDateMonth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 28, 1, 2),
    _CcmeAfterHrsBlockDateMonth_Type()
)
ccmeAfterHrsBlockDateMonth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockDateMonth.setStatus("current")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockDateMonth.setDescription("Indicates the month of the year during which the 'after hours block' service is active.")


class _CcmeAfterHrsBlockDate_Type(Integer32):
    """Custom type ccmeAfterHrsBlockDate based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 31),
    )


_CcmeAfterHrsBlockDate_Type.__name__ = "Integer32"
_CcmeAfterHrsBlockDate_Object = MibTableColumn
ccmeAfterHrsBlockDate = _CcmeAfterHrsBlockDate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 28, 1, 3),
    _CcmeAfterHrsBlockDate_Type()
)
ccmeAfterHrsBlockDate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockDate.setStatus("current")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockDate.setDescription("Indicates the day of the month during which the 'after hours block' service is activated.")


class _CcmeAfterHrsBlockDateStartHour_Type(Integer32):
    """Custom type ccmeAfterHrsBlockDateStartHour based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 23),
    )


_CcmeAfterHrsBlockDateStartHour_Type.__name__ = "Integer32"
_CcmeAfterHrsBlockDateStartHour_Object = MibTableColumn
ccmeAfterHrsBlockDateStartHour = _CcmeAfterHrsBlockDateStartHour_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 28, 1, 4),
    _CcmeAfterHrsBlockDateStartHour_Type()
)
ccmeAfterHrsBlockDateStartHour.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockDateStartHour.setStatus("current")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockDateStartHour.setDescription("Indicates the hour of the day during which the 'after hours block' service is activated.")


class _CcmeAfterHrsBlockDateStartMin_Type(Integer32):
    """Custom type ccmeAfterHrsBlockDateStartMin based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 59),
    )


_CcmeAfterHrsBlockDateStartMin_Type.__name__ = "Integer32"
_CcmeAfterHrsBlockDateStartMin_Object = MibTableColumn
ccmeAfterHrsBlockDateStartMin = _CcmeAfterHrsBlockDateStartMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 28, 1, 5),
    _CcmeAfterHrsBlockDateStartMin_Type()
)
ccmeAfterHrsBlockDateStartMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockDateStartMin.setStatus("current")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockDateStartMin.setDescription("Indicates the minute in the ccmeAfterHrsBlockDateStartHour from which the 'after hours block' service is activated.")


class _CcmeAfterHrsBlockDateStopHour_Type(Integer32):
    """Custom type ccmeAfterHrsBlockDateStopHour based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 23),
    )


_CcmeAfterHrsBlockDateStopHour_Type.__name__ = "Integer32"
_CcmeAfterHrsBlockDateStopHour_Object = MibTableColumn
ccmeAfterHrsBlockDateStopHour = _CcmeAfterHrsBlockDateStopHour_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 28, 1, 6),
    _CcmeAfterHrsBlockDateStopHour_Type()
)
ccmeAfterHrsBlockDateStopHour.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockDateStopHour.setStatus("current")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockDateStopHour.setDescription("Indicates the hour of the day during which during which the 'after hours block' service is deactivated.")


class _CcmeAfterHrsBlockDateStopMin_Type(Integer32):
    """Custom type ccmeAfterHrsBlockDateStopMin based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 59),
    )


_CcmeAfterHrsBlockDateStopMin_Type.__name__ = "Integer32"
_CcmeAfterHrsBlockDateStopMin_Object = MibTableColumn
ccmeAfterHrsBlockDateStopMin = _CcmeAfterHrsBlockDateStopMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 28, 1, 7),
    _CcmeAfterHrsBlockDateStopMin_Type()
)
ccmeAfterHrsBlockDateStopMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockDateStopMin.setStatus("current")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockDateStopMin.setDescription("Indicates the minute in the ccmeAfterHrsBlockDateStopHour after which the 'after hours block' service is deactivated.")
_CcmeAfterHrsBlockDayTable_Object = MibTable
ccmeAfterHrsBlockDayTable = _CcmeAfterHrsBlockDayTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 29)
)
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockDayTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockDayTable.setDescription("A list of recurring time period based on day of week during which outgoing calls that match defined block patterns are blocked on IP phones.")
_CcmeAfterHrsBlockDayEntry_Object = MibTableRow
ccmeAfterHrsBlockDayEntry = _CcmeAfterHrsBlockDayEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 29, 1)
)
ccmeAfterHrsBlockDayEntry.setIndexNames(
    (0, "CISCO-CCME-MIB", "ccmeAfterHrsBlockDayIndex"),
)
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockDayEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockDayEntry.setDescription("Information on a configured after hour block pattern day. There is an entry in this table for each entry that is configured on this device. An entry is deleted from this table once an 'after hour block' day configuration is removed from this device.")


class _CcmeAfterHrsBlockDayIndex_Type(Integer32):
    """Custom type ccmeAfterHrsBlockDayIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 7),
    )


_CcmeAfterHrsBlockDayIndex_Type.__name__ = "Integer32"
_CcmeAfterHrsBlockDayIndex_Object = MibTableColumn
ccmeAfterHrsBlockDayIndex = _CcmeAfterHrsBlockDayIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 29, 1, 1),
    _CcmeAfterHrsBlockDayIndex_Type()
)
ccmeAfterHrsBlockDayIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockDayIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockDayIndex.setDescription("An arbitrary and unique index for this CcmeAfterHrsBlockDayEntry.")


class _CcmeAfterHrsBlockDay_Type(Integer32):
    """Custom type ccmeAfterHrsBlockDay based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("sun", 1),
          ("mon", 2),
          ("tue", 3),
          ("wed", 4),
          ("thu", 5),
          ("fri", 6),
          ("sat", 7))
    )


_CcmeAfterHrsBlockDay_Type.__name__ = "Integer32"
_CcmeAfterHrsBlockDay_Object = MibTableColumn
ccmeAfterHrsBlockDay = _CcmeAfterHrsBlockDay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 29, 1, 2),
    _CcmeAfterHrsBlockDay_Type()
)
ccmeAfterHrsBlockDay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockDay.setStatus("current")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockDay.setDescription("Indicates the day of the week during which the 'after hours block' service is active.")


class _CcmeAfterHrsBlockDayStartHour_Type(Integer32):
    """Custom type ccmeAfterHrsBlockDayStartHour based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 23),
    )


_CcmeAfterHrsBlockDayStartHour_Type.__name__ = "Integer32"
_CcmeAfterHrsBlockDayStartHour_Object = MibTableColumn
ccmeAfterHrsBlockDayStartHour = _CcmeAfterHrsBlockDayStartHour_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 29, 1, 3),
    _CcmeAfterHrsBlockDayStartHour_Type()
)
ccmeAfterHrsBlockDayStartHour.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockDayStartHour.setStatus("current")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockDayStartHour.setDescription("Indicates the hour of the day during which the 'after hours block' service is activated.")


class _CcmeAfterHrsBlockDayStartMin_Type(Integer32):
    """Custom type ccmeAfterHrsBlockDayStartMin based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 59),
    )


_CcmeAfterHrsBlockDayStartMin_Type.__name__ = "Integer32"
_CcmeAfterHrsBlockDayStartMin_Object = MibTableColumn
ccmeAfterHrsBlockDayStartMin = _CcmeAfterHrsBlockDayStartMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 29, 1, 4),
    _CcmeAfterHrsBlockDayStartMin_Type()
)
ccmeAfterHrsBlockDayStartMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockDayStartMin.setStatus("current")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockDayStartMin.setDescription("Indicates the minute in the ccmeAfterHrsBlockDayStartHour from which the 'after hours block' service is activated.")


class _CcmeAfterHrsBlockDayStopHour_Type(Integer32):
    """Custom type ccmeAfterHrsBlockDayStopHour based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 23),
    )


_CcmeAfterHrsBlockDayStopHour_Type.__name__ = "Integer32"
_CcmeAfterHrsBlockDayStopHour_Object = MibTableColumn
ccmeAfterHrsBlockDayStopHour = _CcmeAfterHrsBlockDayStopHour_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 29, 1, 5),
    _CcmeAfterHrsBlockDayStopHour_Type()
)
ccmeAfterHrsBlockDayStopHour.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockDayStopHour.setStatus("current")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockDayStopHour.setDescription("Indicates the hour of the day during which during which the 'after hours block' service is deactivated.")


class _CcmeAfterHrsBlockDayStopMin_Type(Integer32):
    """Custom type ccmeAfterHrsBlockDayStopMin based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 59),
    )


_CcmeAfterHrsBlockDayStopMin_Type.__name__ = "Integer32"
_CcmeAfterHrsBlockDayStopMin_Object = MibTableColumn
ccmeAfterHrsBlockDayStopMin = _CcmeAfterHrsBlockDayStopMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 29, 1, 6),
    _CcmeAfterHrsBlockDayStopMin_Type()
)
ccmeAfterHrsBlockDayStopMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockDayStopMin.setStatus("current")
if mibBuilder.loadTexts:
    ccmeAfterHrsBlockDayStopMin.setDescription("Indicates the minute in the ccmeAfterHrsBlockDayStopHour after which the 'after hours block' service is deactivated.")
_CcmeNightServiceCode_Type = CcmeNightServiceCodeString
_CcmeNightServiceCode_Object = MibScalar
ccmeNightServiceCode = _CcmeNightServiceCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 30),
    _CcmeNightServiceCode_Type()
)
ccmeNightServiceCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeNightServiceCode.setStatus("current")
if mibBuilder.loadTexts:
    ccmeNightServiceCode.setDescription("Indicates the configured night service code that disables or enables night service on IP phones. The code is the digit code that a user enters at an IP phone to disable or enable night service. The code begins with '*' (asterisk).")
_CcmeNightServiceDateTable_Object = MibTable
ccmeNightServiceDateTable = _CcmeNightServiceDateTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 31)
)
if mibBuilder.loadTexts:
    ccmeNightServiceDateTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmeNightServiceDateTable.setDescription("A list of recurring time period based on date of month during which night service is active.")
_CcmeNightServiceDateEntry_Object = MibTableRow
ccmeNightServiceDateEntry = _CcmeNightServiceDateEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 31, 1)
)
ccmeNightServiceDateEntry.setIndexNames(
    (0, "CISCO-CCME-MIB", "ccmeNightServiceDateIndex"),
)
if mibBuilder.loadTexts:
    ccmeNightServiceDateEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmeNightServiceDateEntry.setDescription("Information on a configured night service date pattern. There is an entry in this table for each entry that is configured on this device. An entry is deleted from this table once a night service configuration is removed from this device.")


class _CcmeNightServiceDateIndex_Type(Integer32):
    """Custom type ccmeNightServiceDateIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 31),
    )


_CcmeNightServiceDateIndex_Type.__name__ = "Integer32"
_CcmeNightServiceDateIndex_Object = MibTableColumn
ccmeNightServiceDateIndex = _CcmeNightServiceDateIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 31, 1, 1),
    _CcmeNightServiceDateIndex_Type()
)
ccmeNightServiceDateIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmeNightServiceDateIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmeNightServiceDateIndex.setDescription("An arbitrary and unique index for this CcmeNightServiceDateEntry.")


class _CcmeNightServiceDateMonth_Type(Integer32):
    """Custom type ccmeNightServiceDateMonth based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12)
        )
    )
    namedValues = NamedValues(
        *(("jan", 1),
          ("feb", 2),
          ("mar", 3),
          ("apr", 4),
          ("may", 5),
          ("jun", 6),
          ("jul", 7),
          ("aug", 8),
          ("sep", 9),
          ("oct", 10),
          ("nov", 11),
          ("dec", 12))
    )


_CcmeNightServiceDateMonth_Type.__name__ = "Integer32"
_CcmeNightServiceDateMonth_Object = MibTableColumn
ccmeNightServiceDateMonth = _CcmeNightServiceDateMonth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 31, 1, 2),
    _CcmeNightServiceDateMonth_Type()
)
ccmeNightServiceDateMonth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeNightServiceDateMonth.setStatus("current")
if mibBuilder.loadTexts:
    ccmeNightServiceDateMonth.setDescription("Indicates the month of the year during which the night service is active.")


class _CcmeNightServiceDate_Type(Integer32):
    """Custom type ccmeNightServiceDate based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 31),
    )


_CcmeNightServiceDate_Type.__name__ = "Integer32"
_CcmeNightServiceDate_Object = MibTableColumn
ccmeNightServiceDate = _CcmeNightServiceDate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 31, 1, 3),
    _CcmeNightServiceDate_Type()
)
ccmeNightServiceDate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeNightServiceDate.setStatus("current")
if mibBuilder.loadTexts:
    ccmeNightServiceDate.setDescription("Indicates the day of the month during which the night service is activated.")


class _CcmeNightServiceDateStartHour_Type(Integer32):
    """Custom type ccmeNightServiceDateStartHour based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 23),
    )


_CcmeNightServiceDateStartHour_Type.__name__ = "Integer32"
_CcmeNightServiceDateStartHour_Object = MibTableColumn
ccmeNightServiceDateStartHour = _CcmeNightServiceDateStartHour_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 31, 1, 4),
    _CcmeNightServiceDateStartHour_Type()
)
ccmeNightServiceDateStartHour.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeNightServiceDateStartHour.setStatus("current")
if mibBuilder.loadTexts:
    ccmeNightServiceDateStartHour.setDescription("Indicates the hour of the date during which the night service is activated.")


class _CcmeNightServiceDateStartMin_Type(Integer32):
    """Custom type ccmeNightServiceDateStartMin based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 59),
    )


_CcmeNightServiceDateStartMin_Type.__name__ = "Integer32"
_CcmeNightServiceDateStartMin_Object = MibTableColumn
ccmeNightServiceDateStartMin = _CcmeNightServiceDateStartMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 31, 1, 5),
    _CcmeNightServiceDateStartMin_Type()
)
ccmeNightServiceDateStartMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeNightServiceDateStartMin.setStatus("current")
if mibBuilder.loadTexts:
    ccmeNightServiceDateStartMin.setDescription("Indicates the minute in the ccmeNightServiceDateStartHour during which the night service is activated.")


class _CcmeNightServiceDateStopHour_Type(Integer32):
    """Custom type ccmeNightServiceDateStopHour based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 23),
    )


_CcmeNightServiceDateStopHour_Type.__name__ = "Integer32"
_CcmeNightServiceDateStopHour_Object = MibTableColumn
ccmeNightServiceDateStopHour = _CcmeNightServiceDateStopHour_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 31, 1, 6),
    _CcmeNightServiceDateStopHour_Type()
)
ccmeNightServiceDateStopHour.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeNightServiceDateStopHour.setStatus("current")
if mibBuilder.loadTexts:
    ccmeNightServiceDateStopHour.setDescription("Indicates the hour of the date during which during which the night service is deactivated.")


class _CcmeNightServiceDateStopMin_Type(Integer32):
    """Custom type ccmeNightServiceDateStopMin based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 59),
    )


_CcmeNightServiceDateStopMin_Type.__name__ = "Integer32"
_CcmeNightServiceDateStopMin_Object = MibTableColumn
ccmeNightServiceDateStopMin = _CcmeNightServiceDateStopMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 31, 1, 7),
    _CcmeNightServiceDateStopMin_Type()
)
ccmeNightServiceDateStopMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeNightServiceDateStopMin.setStatus("current")
if mibBuilder.loadTexts:
    ccmeNightServiceDateStopMin.setDescription("Indicates the minute in the ccmeNightServiceDateStopHour during which the night service is deactivated.")
_CcmeNightServiceDayTable_Object = MibTable
ccmeNightServiceDayTable = _CcmeNightServiceDayTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 32)
)
if mibBuilder.loadTexts:
    ccmeNightServiceDayTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmeNightServiceDayTable.setDescription("A list of recurring time period associated with a day of the week during which night service is active.")
_CcmeNightServiceDayEntry_Object = MibTableRow
ccmeNightServiceDayEntry = _CcmeNightServiceDayEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 32, 1)
)
ccmeNightServiceDayEntry.setIndexNames(
    (0, "CISCO-CCME-MIB", "ccmeNightServiceDayIndex"),
)
if mibBuilder.loadTexts:
    ccmeNightServiceDayEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmeNightServiceDayEntry.setDescription("Information on a configured night service day pattern. There is an entry in this table for each entry that is configured on this device. An entry is deleted from this table once a night service configuration is removed from this device.")


class _CcmeNightServiceDayIndex_Type(Integer32):
    """Custom type ccmeNightServiceDayIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 7),
    )


_CcmeNightServiceDayIndex_Type.__name__ = "Integer32"
_CcmeNightServiceDayIndex_Object = MibTableColumn
ccmeNightServiceDayIndex = _CcmeNightServiceDayIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 32, 1, 1),
    _CcmeNightServiceDayIndex_Type()
)
ccmeNightServiceDayIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmeNightServiceDayIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmeNightServiceDayIndex.setDescription("An arbitrary and unique index for this CcmeNightServiceDayEntry.")


class _CcmeNightServiceDay_Type(Integer32):
    """Custom type ccmeNightServiceDay based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("sun", 1),
          ("mon", 2),
          ("tue", 3),
          ("wed", 4),
          ("thu", 5),
          ("fri", 6),
          ("sat", 7))
    )


_CcmeNightServiceDay_Type.__name__ = "Integer32"
_CcmeNightServiceDay_Object = MibTableColumn
ccmeNightServiceDay = _CcmeNightServiceDay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 32, 1, 2),
    _CcmeNightServiceDay_Type()
)
ccmeNightServiceDay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeNightServiceDay.setStatus("current")
if mibBuilder.loadTexts:
    ccmeNightServiceDay.setDescription("Indicates the day of the week during which the night service is active.")


class _CcmeNightServiceDayStartHour_Type(Integer32):
    """Custom type ccmeNightServiceDayStartHour based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 23),
    )


_CcmeNightServiceDayStartHour_Type.__name__ = "Integer32"
_CcmeNightServiceDayStartHour_Object = MibTableColumn
ccmeNightServiceDayStartHour = _CcmeNightServiceDayStartHour_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 32, 1, 3),
    _CcmeNightServiceDayStartHour_Type()
)
ccmeNightServiceDayStartHour.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeNightServiceDayStartHour.setStatus("current")
if mibBuilder.loadTexts:
    ccmeNightServiceDayStartHour.setDescription("Indicates the hour of the day during which the night service is activated.")


class _CcmeNightServiceDayStartMin_Type(Integer32):
    """Custom type ccmeNightServiceDayStartMin based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 59),
    )


_CcmeNightServiceDayStartMin_Type.__name__ = "Integer32"
_CcmeNightServiceDayStartMin_Object = MibTableColumn
ccmeNightServiceDayStartMin = _CcmeNightServiceDayStartMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 32, 1, 4),
    _CcmeNightServiceDayStartMin_Type()
)
ccmeNightServiceDayStartMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeNightServiceDayStartMin.setStatus("current")
if mibBuilder.loadTexts:
    ccmeNightServiceDayStartMin.setDescription("Indicates the minute in the ccmeNightServiceDayStartHour during which the night service is activated.")


class _CcmeNightServiceDayStopHour_Type(Integer32):
    """Custom type ccmeNightServiceDayStopHour based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 23),
    )


_CcmeNightServiceDayStopHour_Type.__name__ = "Integer32"
_CcmeNightServiceDayStopHour_Object = MibTableColumn
ccmeNightServiceDayStopHour = _CcmeNightServiceDayStopHour_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 32, 1, 5),
    _CcmeNightServiceDayStopHour_Type()
)
ccmeNightServiceDayStopHour.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeNightServiceDayStopHour.setStatus("current")
if mibBuilder.loadTexts:
    ccmeNightServiceDayStopHour.setDescription("Indicates the hour of the day during which during which the night service is deactivated.")


class _CcmeNightServiceDayStopMin_Type(Integer32):
    """Custom type ccmeNightServiceDayStopMin based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 59),
    )


_CcmeNightServiceDayStopMin_Type.__name__ = "Integer32"
_CcmeNightServiceDayStopMin_Object = MibTableColumn
ccmeNightServiceDayStopMin = _CcmeNightServiceDayStopMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 32, 1, 6),
    _CcmeNightServiceDayStopMin_Type()
)
ccmeNightServiceDayStopMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeNightServiceDayStopMin.setStatus("current")
if mibBuilder.loadTexts:
    ccmeNightServiceDayStopMin.setDescription("Indicates the minute in the ccmeNightServiceDayStopHour during which the night service is deactivated.")
_CcmeFXOHookFlashEnabled_Type = TruthValue
_CcmeFXOHookFlashEnabled_Object = MibScalar
ccmeFXOHookFlashEnabled = _CcmeFXOHookFlashEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 33),
    _CcmeFXOHookFlashEnabled_Type()
)
ccmeFXOHookFlashEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeFXOHookFlashEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ccmeFXOHookFlashEnabled.setDescription("Indicates whether Flash soft key display on IP Phone is enabled. Flash softkey is provided Cisco IP phones 7940 and 7960 users on Foreign Exchange Office (FXO) lines attached to the Cisco CallManager Express system. 'true' means Flash soft key display on IP Phones is enabled. 'false' means that the Flash soft key on IP phones is not displayed in a Cisco CallManager Express system.")
_CcmeSecondaryDialTonePrefix_Type = CcmeDigitPatternString
_CcmeSecondaryDialTonePrefix_Object = MibScalar
ccmeSecondaryDialTonePrefix = _CcmeSecondaryDialTonePrefix_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 34),
    _CcmeSecondaryDialTonePrefix_Type()
)
ccmeSecondaryDialTonePrefix.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeSecondaryDialTonePrefix.setStatus("current")
if mibBuilder.loadTexts:
    ccmeSecondaryDialTonePrefix.setDescription("Indicates secondary dial tone access prefix digit string. If secondary dial tone is not configured on this device, in such case the object returns a zero length string. Example - 9.")
_CcmeWebAdminSystemUser_Type = SnmpAdminString
_CcmeWebAdminSystemUser_Object = MibScalar
ccmeWebAdminSystemUser = _CcmeWebAdminSystemUser_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 35),
    _CcmeWebAdminSystemUser_Type()
)
ccmeWebAdminSystemUser.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeWebAdminSystemUser.setStatus("current")
if mibBuilder.loadTexts:
    ccmeWebAdminSystemUser.setDescription("Indicates login username for a Cisco CallManager Express system administrator.")


class _CcmeWebAdminCustomerUser_Type(SnmpAdminString):
    """Custom type ccmeWebAdminCustomerUser based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CcmeWebAdminCustomerUser_Type.__name__ = "SnmpAdminString"
_CcmeWebAdminCustomerUser_Object = MibScalar
ccmeWebAdminCustomerUser = _CcmeWebAdminCustomerUser_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 36),
    _CcmeWebAdminCustomerUser_Type()
)
ccmeWebAdminCustomerUser.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeWebAdminCustomerUser.setStatus("current")
if mibBuilder.loadTexts:
    ccmeWebAdminCustomerUser.setDescription("Indicates login username for a Cisco CallManager Express customer administrator.")


class _CcmeSystemMessage_Type(SnmpAdminString):
    """Custom type ccmeSystemMessage based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CcmeSystemMessage_Type.__name__ = "SnmpAdminString"
_CcmeSystemMessage_Object = MibScalar
ccmeSystemMessage = _CcmeSystemMessage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 37),
    _CcmeSystemMessage_Type()
)
ccmeSystemMessage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeSystemMessage.setStatus("current")
if mibBuilder.loadTexts:
    ccmeSystemMessage.setDescription("Indicates the configured text system message for display on idle Cisco IP phone 7940's and 7960's in a Cisco CallManager Express system. The text message is Alpha numeric string of up to 32 characters to disply when the phone is idle.")
_CcmeDialplanPatternTable_Object = MibTable
ccmeDialplanPatternTable = _CcmeDialplanPatternTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 38)
)
if mibBuilder.loadTexts:
    ccmeDialplanPatternTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmeDialplanPatternTable.setDescription("A list of Dialplan patterns configured on this device.")
_CcmeDialplanPatternEntry_Object = MibTableRow
ccmeDialplanPatternEntry = _CcmeDialplanPatternEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 38, 1)
)
ccmeDialplanPatternEntry.setIndexNames(
    (0, "CISCO-CCME-MIB", "ccmeDialplanPatternIndex"),
)
if mibBuilder.loadTexts:
    ccmeDialplanPatternEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmeDialplanPatternEntry.setDescription("Information on a dialplan pattern configured. There is an entry in this table for each Dialplan Pattern that is configured on this device.")


class _CcmeDialplanPatternIndex_Type(Integer32):
    """Custom type ccmeDialplanPatternIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 5),
    )


_CcmeDialplanPatternIndex_Type.__name__ = "Integer32"
_CcmeDialplanPatternIndex_Object = MibTableColumn
ccmeDialplanPatternIndex = _CcmeDialplanPatternIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 38, 1, 1),
    _CcmeDialplanPatternIndex_Type()
)
ccmeDialplanPatternIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmeDialplanPatternIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmeDialplanPatternIndex.setDescription("An arbitrary and unique index for this ccmeDialplanPatternTable.")


class _CcmeDialplanPatternTag_Type(Integer32):
    """Custom type ccmeDialplanPatternTag based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 5),
    )


_CcmeDialplanPatternTag_Type.__name__ = "Integer32"
_CcmeDialplanPatternTag_Object = MibTableColumn
ccmeDialplanPatternTag = _CcmeDialplanPatternTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 38, 1, 2),
    _CcmeDialplanPatternTag_Type()
)
ccmeDialplanPatternTag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeDialplanPatternTag.setStatus("current")
if mibBuilder.loadTexts:
    ccmeDialplanPatternTag.setDescription("Indicates the number that identifies the dial-plan pattern.")


class _CcmeDialplanExtLength_Type(Integer32):
    """Custom type ccmeDialplanExtLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_CcmeDialplanExtLength_Type.__name__ = "Integer32"
_CcmeDialplanExtLength_Object = MibTableColumn
ccmeDialplanExtLength = _CcmeDialplanExtLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 38, 1, 3),
    _CcmeDialplanExtLength_Type()
)
ccmeDialplanExtLength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeDialplanExtLength.setStatus("current")
if mibBuilder.loadTexts:
    ccmeDialplanExtLength.setDescription("Indicates length of digit extension for Dial plan pattern extension.")
_CcmeDialplanPattern_Type = CcmeDigitPatternString
_CcmeDialplanPattern_Object = MibTableColumn
ccmeDialplanPattern = _CcmeDialplanPattern_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 38, 1, 4),
    _CcmeDialplanPattern_Type()
)
ccmeDialplanPattern.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeDialplanPattern.setStatus("current")
if mibBuilder.loadTexts:
    ccmeDialplanPattern.setDescription("Indicates string of digits forming a dial-plan pattern, such as the area code, the prefix, and the first one or two digits of the extension number, plus wild card markers or dots (.) for the remainder of the extension number digits. Example - 40854.....")
_CcmeDialplanExtPattern_Type = CcmeDigitPatternString
_CcmeDialplanExtPattern_Object = MibTableColumn
ccmeDialplanExtPattern = _CcmeDialplanExtPattern_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 38, 1, 5),
    _CcmeDialplanExtPattern_Type()
)
ccmeDialplanExtPattern.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeDialplanExtPattern.setStatus("current")
if mibBuilder.loadTexts:
    ccmeDialplanExtPattern.setDescription("Indicates string of digits forming the extension number leading digit pattern that are used when the leading digits of the extension number are different from the E.164 telephone number leading digits defined by the ccmeDialplanPattern object.")
_CcmeDialplanAllowRegiEnabled_Type = TruthValue
_CcmeDialplanAllowRegiEnabled_Object = MibTableColumn
ccmeDialplanAllowRegiEnabled = _CcmeDialplanAllowRegiEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 38, 1, 6),
    _CcmeDialplanAllowRegiEnabled_Type()
)
ccmeDialplanAllowRegiEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeDialplanAllowRegiEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ccmeDialplanAllowRegiEnabled.setDescription("Indicates whether the E.164 number in the dial peer is allowed to register with the gatekeeper. 'true' means that the registration is allowed. 'false' means that the registration is disabled.")


class _CcmeKeepAliveTimeout_Type(Integer32):
    """Custom type ccmeKeepAliveTimeout based on Integer32"""
    defaultValue = 30

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 65535),
    )


_CcmeKeepAliveTimeout_Type.__name__ = "Integer32"
_CcmeKeepAliveTimeout_Object = MibScalar
ccmeKeepAliveTimeout = _CcmeKeepAliveTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 39),
    _CcmeKeepAliveTimeout_Type()
)
ccmeKeepAliveTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeKeepAliveTimeout.setStatus("current")
if mibBuilder.loadTexts:
    ccmeKeepAliveTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    ccmeKeepAliveTimeout.setDescription("Indicates the length of time interval between successive keepalive messages from this device to IP phones.")


class _CcmeInterDigitTimeout_Type(Integer32):
    """Custom type ccmeInterDigitTimeout based on Integer32"""
    defaultValue = 10

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(2, 120),
    )


_CcmeInterDigitTimeout_Type.__name__ = "Integer32"
_CcmeInterDigitTimeout_Object = MibScalar
ccmeInterDigitTimeout = _CcmeInterDigitTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 40),
    _CcmeInterDigitTimeout_Type()
)
ccmeInterDigitTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeInterDigitTimeout.setStatus("current")
if mibBuilder.loadTexts:
    ccmeInterDigitTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    ccmeInterDigitTimeout.setDescription("Indicates the length of time interval for interdigit timeout for Cisco IP phones.")


class _CcmeBusyTimeout_Type(Integer32):
    """Custom type ccmeBusyTimeout based on Integer32"""
    defaultValue = 10

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 30),
    )


_CcmeBusyTimeout_Type.__name__ = "Integer32"
_CcmeBusyTimeout_Object = MibScalar
ccmeBusyTimeout = _CcmeBusyTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 41),
    _CcmeBusyTimeout_Type()
)
ccmeBusyTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeBusyTimeout.setStatus("current")
if mibBuilder.loadTexts:
    ccmeBusyTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    ccmeBusyTimeout.setDescription("Indicates amount of wait time after which the call is disconnected from a busy signal.")


class _CcmeAlertTimeout_Type(Integer32):
    """Custom type ccmeAlertTimeout based on Integer32"""
    defaultValue = 180

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 60000),
    )


_CcmeAlertTimeout_Type.__name__ = "Integer32"
_CcmeAlertTimeout_Object = MibScalar
ccmeAlertTimeout = _CcmeAlertTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 42),
    _CcmeAlertTimeout_Type()
)
ccmeAlertTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeAlertTimeout.setStatus("current")
if mibBuilder.loadTexts:
    ccmeAlertTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    ccmeAlertTimeout.setDescription("Indicates the length of time interval for which Cisco CallManager Express allows the IP phone to alert (ring) if a call is not answered.")
_CcmeEphoneConfTable_Object = MibTable
ccmeEphoneConfTable = _CcmeEphoneConfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 43)
)
if mibBuilder.loadTexts:
    ccmeEphoneConfTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneConfTable.setDescription("A list of IP phones (Ephones or EthernetPhones) configured on this device.")
_CcmeEphoneConfEntry_Object = MibTableRow
ccmeEphoneConfEntry = _CcmeEphoneConfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 43, 1)
)
ccmeEphoneConfEntry.setIndexNames(
    (0, "CISCO-CCME-MIB", "ccmeEphoneTag"),
)
if mibBuilder.loadTexts:
    ccmeEphoneConfEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneConfEntry.setDescription("Information about a configured IP phone. There is an entry in this table for each IP Phone that is configured on this device. An entry is deleted in this table once an IP Phone configuration is removed from this device.")


class _CcmeEphoneTag_Type(Integer32):
    """Custom type ccmeEphoneTag based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 120),
    )


_CcmeEphoneTag_Type.__name__ = "Integer32"
_CcmeEphoneTag_Object = MibTableColumn
ccmeEphoneTag = _CcmeEphoneTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 43, 1, 1),
    _CcmeEphoneTag_Type()
)
ccmeEphoneTag.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmeEphoneTag.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneTag.setDescription("An number that uniquely identifies a IP phone configured on the device. The maximum number of Ephone entries varies among Cisco IOS platforms and may be less than 120.")
_CcmeEphoneIpAddressType_Type = InetAddressType
_CcmeEphoneIpAddressType_Object = MibTableColumn
ccmeEphoneIpAddressType = _CcmeEphoneIpAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 43, 1, 2),
    _CcmeEphoneIpAddressType_Type()
)
ccmeEphoneIpAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneIpAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneIpAddressType.setDescription("Address type of ccmeEphoneIpAddress. Only IPv4 and IPv6 addresses are expected.")
_CcmeEphoneIpAddress_Type = InetAddress
_CcmeEphoneIpAddress_Object = MibTableColumn
ccmeEphoneIpAddress = _CcmeEphoneIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 43, 1, 3),
    _CcmeEphoneIpAddress_Type()
)
ccmeEphoneIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneIpAddress.setDescription("Indicates the designated IP address to this Cisco IP phone (Ephone) configured on this device.")
_CcmeEphoneMacAddress_Type = MacAddress
_CcmeEphoneMacAddress_Object = MibTableColumn
ccmeEphoneMacAddress = _CcmeEphoneMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 43, 1, 4),
    _CcmeEphoneMacAddress_Type()
)
ccmeEphoneMacAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneMacAddress.setDescription("The MAC address of a Cisco IP phone.")
_CcmeEphoneModel_Type = SnmpAdminString
_CcmeEphoneModel_Object = MibTableColumn
ccmeEphoneModel = _CcmeEphoneModel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 43, 1, 5),
    _CcmeEphoneModel_Type()
)
ccmeEphoneModel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneModel.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneModel.setDescription("Type and model of Cisco IP phone.")
_CcmeEphoneUsername_Type = SnmpAdminString
_CcmeEphoneUsername_Object = MibTableColumn
ccmeEphoneUsername = _CcmeEphoneUsername_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 43, 1, 6),
    _CcmeEphoneUsername_Type()
)
ccmeEphoneUsername.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneUsername.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneUsername.setDescription("Indicates the username of the local Cisco IP phone user. Default is 'Admin'. The login account allows a phone user to access a web-based GUI to view information and change some personal settings for the phone user's own phone only. A login account is also required for users of Telephony Application Programming Interface (TAPI) aware PC applications, which can register with this device and exercise remote-control operations of Cisco IP phones.")


class _CcmeEphoneKeepAlive_Type(Integer32):
    """Custom type ccmeEphoneKeepAlive based on Integer32"""
    defaultValue = 30

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 65535),
    )


_CcmeEphoneKeepAlive_Type.__name__ = "Integer32"
_CcmeEphoneKeepAlive_Object = MibTableColumn
ccmeEphoneKeepAlive = _CcmeEphoneKeepAlive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 43, 1, 7),
    _CcmeEphoneKeepAlive_Type()
)
ccmeEphoneKeepAlive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneKeepAlive.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneKeepAlive.setUnits("seconds")
if mibBuilder.loadTexts:
    ccmeEphoneKeepAlive.setDescription("Indicates the time interval between successive keepalive messages from this device to this particular IP phone. If the router fails to receive three successive keepalive messages, it considers the phone to be out of service until the phone re-registers.")


class _CcmeEphoneAutoLineOut_Type(Integer32):
    """Custom type ccmeEphoneAutoLineOut based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 34),
    )


_CcmeEphoneAutoLineOut_Type.__name__ = "Integer32"
_CcmeEphoneAutoLineOut_Object = MibTableColumn
ccmeEphoneAutoLineOut = _CcmeEphoneAutoLineOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 43, 1, 8),
    _CcmeEphoneAutoLineOut_Type()
)
ccmeEphoneAutoLineOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneAutoLineOut.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneAutoLineOut.setDescription("Indicates the line (Ephone-DN) that will be selected for out going calls when this Cisco IP phone goes off-hook.")


class _CcmeEphonePagingDn_Type(Integer32):
    """Custom type ccmeEphonePagingDn based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 208),
    )


_CcmeEphonePagingDn_Type.__name__ = "Integer32"
_CcmeEphonePagingDn_Object = MibTableColumn
ccmeEphonePagingDn = _CcmeEphonePagingDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 43, 1, 9),
    _CcmeEphonePagingDn_Type()
)
ccmeEphonePagingDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphonePagingDn.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphonePagingDn.setDescription("Indicates the audio paging DN group configured for this Cisco IP phone.")


class _CcmeEphoneAddon_Type(Integer32):
    """Custom type ccmeEphoneAddon based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2),
    )


_CcmeEphoneAddon_Type.__name__ = "Integer32"
_CcmeEphoneAddon_Object = MibTableColumn
ccmeEphoneAddon = _CcmeEphoneAddon_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 43, 1, 10),
    _CcmeEphoneAddon_Type()
)
ccmeEphoneAddon.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneAddon.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneAddon.setDescription("Indicates the number of add on modules (Cisco IP phone 7914) that are attached to this phone.")


class _CcmeEphoneTemplate_Type(Integer32):
    """Custom type ccmeEphoneTemplate based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 5),
    )


_CcmeEphoneTemplate_Type.__name__ = "Integer32"
_CcmeEphoneTemplate_Object = MibTableColumn
ccmeEphoneTemplate = _CcmeEphoneTemplate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 43, 1, 11),
    _CcmeEphoneTemplate_Type()
)
ccmeEphoneTemplate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneTemplate.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneTemplate.setDescription("Indicates the Ephone template tag associated with this IP phone.")


class _CcmeEphonePagingPolicy_Type(Integer32):
    """Custom type ccmeEphonePagingPolicy based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("unicast", 1),
          ("multicast", 2))
    )


_CcmeEphonePagingPolicy_Type.__name__ = "Integer32"
_CcmeEphonePagingPolicy_Object = MibTableColumn
ccmeEphonePagingPolicy = _CcmeEphonePagingPolicy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 43, 1, 12),
    _CcmeEphonePagingPolicy_Type()
)
ccmeEphonePagingPolicy.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphonePagingPolicy.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphonePagingPolicy.setDescription("Indicates paging mechanism associated with this Cisco IP phone. unicast(1) - Indicates the Cisco IP phone is not capable of receiving audio paging through multicast and requests that all pages to this phone be sent through unicast. multicast(2) - Audio paging is transmitted to the Cisco IP phone using multicast.")
_CcmeEphoneKeyPhone_Type = TruthValue
_CcmeEphoneKeyPhone_Object = MibTableColumn
ccmeEphoneKeyPhone = _CcmeEphoneKeyPhone_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 43, 1, 13),
    _CcmeEphoneKeyPhone_Type()
)
ccmeEphoneKeyPhone.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneKeyPhone.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneKeyPhone.setDescription("Indicates whether the phone is marked as 'Key' IP phone. 'true' indicates IP phone is configured as Key IP phone. 'false' indicates IP phone is not configured as key IP phone.")
_CcmeEphoneAutoLineInEnabled_Type = TruthValue
_CcmeEphoneAutoLineInEnabled_Object = MibTableColumn
ccmeEphoneAutoLineInEnabled = _CcmeEphoneAutoLineInEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 43, 1, 14),
    _CcmeEphoneAutoLineInEnabled_Type()
)
ccmeEphoneAutoLineInEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneAutoLineInEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneAutoLineInEnabled.setDescription("Indicates automatic line (Ephone-Dn) selection for incoming call is available. 'true' indicates automatic line selection for incoming calls is enabled. 'false' indicates auto-line selection for incoming calls on this Cisco IP phone is disabled.")
_CcmeEphoneAftHrsBlkExmptEnabled_Type = TruthValue
_CcmeEphoneAftHrsBlkExmptEnabled_Object = MibTableColumn
ccmeEphoneAftHrsBlkExmptEnabled = _CcmeEphoneAftHrsBlkExmptEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 43, 1, 15),
    _CcmeEphoneAftHrsBlkExmptEnabled_Type()
)
ccmeEphoneAftHrsBlkExmptEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneAftHrsBlkExmptEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneAftHrsBlkExmptEnabled.setDescription("Indicates whether this Cisco IP phone is exempt from after-hours blocking. 'true' indicates this Cisco IP phone is exempt from after-hour blocking. 'false' indicates is this Cisco IP phone is included in after-hour blocking.")
_CcmeEphoneNightBellSvcEnabled_Type = TruthValue
_CcmeEphoneNightBellSvcEnabled_Object = MibTableColumn
ccmeEphoneNightBellSvcEnabled = _CcmeEphoneNightBellSvcEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 43, 1, 16),
    _CcmeEphoneNightBellSvcEnabled_Type()
)
ccmeEphoneNightBellSvcEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneNightBellSvcEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneNightBellSvcEnabled.setDescription("Indicates night-bell service is available on this Cisco IP Phone. 'true' indicates night-bell service is enabled for this IP phone. 'false' indicates night-bell service is disabled.")
_CcmeEphoneKeepConfEnabled_Type = TruthValue
_CcmeEphoneKeepConfEnabled_Object = MibTableColumn
ccmeEphoneKeepConfEnabled = _CcmeEphoneKeepConfEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 43, 1, 17),
    _CcmeEphoneKeepConfEnabled_Type()
)
ccmeEphoneKeepConfEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneKeepConfEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneKeepConfEnabled.setDescription("Indicates whether the call would be disconnected when conference initiator hangs-up. 'true' - Indicates not to disconnect conference when conference initiator hangs-up. Connect remaining parties together directly using call transfer. 'false' - Disconnect conference when initiator hangs-up.")


class _CcmeEphonePrimaryDn_Type(Unsigned32):
    """Custom type ccmeEphonePrimaryDn based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 208),
    )


_CcmeEphonePrimaryDn_Type.__name__ = "Unsigned32"
_CcmeEphonePrimaryDn_Object = MibTableColumn
ccmeEphonePrimaryDn = _CcmeEphonePrimaryDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 43, 1, 18),
    _CcmeEphonePrimaryDn_Type()
)
ccmeEphonePrimaryDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphonePrimaryDn.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphonePrimaryDn.setDescription("This object indicates the primary extension DN (Ephone-Dn) for this Cisco IP phone. Zero value indicates no primary extension DN is set for this IP phone")
_CcmeEMUserProfileTag_Type = Unsigned32
_CcmeEMUserProfileTag_Object = MibTableColumn
ccmeEMUserProfileTag = _CcmeEMUserProfileTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 43, 1, 19),
    _CcmeEMUserProfileTag_Type()
)
ccmeEMUserProfileTag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEMUserProfileTag.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEMUserProfileTag.setDescription("This object indicates the user profile tag for this Cisco Extension Mobility IP phone. Zero value indicates no user logs into this phone.")
_CcmeEMLogOutProfileTag_Type = Unsigned32
_CcmeEMLogOutProfileTag_Object = MibTableColumn
ccmeEMLogOutProfileTag = _CcmeEMLogOutProfileTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 43, 1, 20),
    _CcmeEMLogOutProfileTag_Type()
)
ccmeEMLogOutProfileTag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEMLogOutProfileTag.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEMLogOutProfileTag.setDescription("This object indicates the logout profile tag configured for this Cisco Extension Mobility IP phone. Zero value indicates this phone is not an Extension Mobility phone.")
_CcmeEphoneSpeedDialConfTable_Object = MibTable
ccmeEphoneSpeedDialConfTable = _CcmeEphoneSpeedDialConfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 44)
)
if mibBuilder.loadTexts:
    ccmeEphoneSpeedDialConfTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneSpeedDialConfTable.setDescription("Information about configured speed dial entries for all IP phones.")
_CcmeEphoneSpeedDialConfEntry_Object = MibTableRow
ccmeEphoneSpeedDialConfEntry = _CcmeEphoneSpeedDialConfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 44, 1)
)
ccmeEphoneSpeedDialConfEntry.setIndexNames(
    (0, "CISCO-CCME-MIB", "ccmeEphoneTag"),
    (0, "CISCO-CCME-MIB", "ccmeEphoneSpeedDialTableIndex"),
)
if mibBuilder.loadTexts:
    ccmeEphoneSpeedDialConfEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneSpeedDialConfEntry.setDescription("Information about all configured speed dial entries for an IP phone. There is an entry created for each Speed Dial configured on this device. An entry is deleted from this table when the speed dial configuration is removed.")


class _CcmeEphoneSpeedDialTableIndex_Type(Integer32):
    """Custom type ccmeEphoneSpeedDialTableIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 34),
    )


_CcmeEphoneSpeedDialTableIndex_Type.__name__ = "Integer32"
_CcmeEphoneSpeedDialTableIndex_Object = MibTableColumn
ccmeEphoneSpeedDialTableIndex = _CcmeEphoneSpeedDialTableIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 44, 1, 1),
    _CcmeEphoneSpeedDialTableIndex_Type()
)
ccmeEphoneSpeedDialTableIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmeEphoneSpeedDialTableIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneSpeedDialTableIndex.setDescription("An arbitrary and unique index for this CcmeEphoneSpeedDialConfEntry.")


class _CcmeEphoneSpeedDialTag_Type(Integer32):
    """Custom type ccmeEphoneSpeedDialTag based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 34),
    )


_CcmeEphoneSpeedDialTag_Type.__name__ = "Integer32"
_CcmeEphoneSpeedDialTag_Object = MibTableColumn
ccmeEphoneSpeedDialTag = _CcmeEphoneSpeedDialTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 44, 1, 2),
    _CcmeEphoneSpeedDialTag_Type()
)
ccmeEphoneSpeedDialTag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneSpeedDialTag.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneSpeedDialTag.setDescription("An unique identifier tag configured for a speed-dial entry.")
_CcmeEphoneSpeedDialNumber_Type = CcmeDigitPatternString
_CcmeEphoneSpeedDialNumber_Object = MibTableColumn
ccmeEphoneSpeedDialNumber = _CcmeEphoneSpeedDialNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 44, 1, 3),
    _CcmeEphoneSpeedDialNumber_Type()
)
ccmeEphoneSpeedDialNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneSpeedDialNumber.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneSpeedDialNumber.setReference("ITU-T E.164, Q.931 chapter 4.5.10")
if mibBuilder.loadTexts:
    ccmeEphoneSpeedDialNumber.setDescription("This object indicates the configured speed dial E.164 phone extension number that is associated with a line (ephone-dn) on this Cisco IP phone.")


class _CcmeEphoneSpeedDialLabel_Type(SnmpAdminString):
    """Custom type ccmeEphoneSpeedDialLabel based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 24),
    )


_CcmeEphoneSpeedDialLabel_Type.__name__ = "SnmpAdminString"
_CcmeEphoneSpeedDialLabel_Object = MibTableColumn
ccmeEphoneSpeedDialLabel = _CcmeEphoneSpeedDialLabel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 44, 1, 4),
    _CcmeEphoneSpeedDialLabel_Type()
)
ccmeEphoneSpeedDialLabel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneSpeedDialLabel.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneSpeedDialLabel.setDescription("Indicates the text to be displayed next to the speed-dial button on Cisco IP Phone.")
_CcmeEphoneFastDialConfTable_Object = MibTable
ccmeEphoneFastDialConfTable = _CcmeEphoneFastDialConfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 45)
)
if mibBuilder.loadTexts:
    ccmeEphoneFastDialConfTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneFastDialConfTable.setDescription("Information about configured fast dial entries for all IP phones.")
_CcmeEphoneFastDialConfEntry_Object = MibTableRow
ccmeEphoneFastDialConfEntry = _CcmeEphoneFastDialConfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 45, 1)
)
ccmeEphoneFastDialConfEntry.setIndexNames(
    (0, "CISCO-CCME-MIB", "ccmeEphoneTag"),
    (0, "CISCO-CCME-MIB", "ccmeEphoneFastDialTableIndex"),
)
if mibBuilder.loadTexts:
    ccmeEphoneFastDialConfEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneFastDialConfEntry.setDescription("Information about all configured fast dial entries for an IP phone. There is an entry created in this table for each Fast dial configured on this device. An entry is deleted from this table when Fast dial configuration is removed from this device.")


class _CcmeEphoneFastDialTableIndex_Type(Integer32):
    """Custom type ccmeEphoneFastDialTableIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 24),
    )


_CcmeEphoneFastDialTableIndex_Type.__name__ = "Integer32"
_CcmeEphoneFastDialTableIndex_Object = MibTableColumn
ccmeEphoneFastDialTableIndex = _CcmeEphoneFastDialTableIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 45, 1, 1),
    _CcmeEphoneFastDialTableIndex_Type()
)
ccmeEphoneFastDialTableIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmeEphoneFastDialTableIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneFastDialTableIndex.setDescription("An arbitrary and unique index for this CcmeEphoneFastDialConfEntry.")
_CcmeEphoneFastDialNumber_Type = CcmeDigitPatternString
_CcmeEphoneFastDialNumber_Object = MibTableColumn
ccmeEphoneFastDialNumber = _CcmeEphoneFastDialNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 45, 1, 2),
    _CcmeEphoneFastDialNumber_Type()
)
ccmeEphoneFastDialNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneFastDialNumber.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneFastDialNumber.setReference("ITU-T E.164, Q.931 chapter 4.5.10")
if mibBuilder.loadTexts:
    ccmeEphoneFastDialNumber.setDescription("This object indicates the configured fast dial E.164 phone extension number that is associated with this Cisco IP phone. No primary number is associated as a default.")


class _CcmeEphoneFastDialName_Type(SnmpAdminString):
    """Custom type ccmeEphoneFastDialName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 30),
    )


_CcmeEphoneFastDialName_Type.__name__ = "SnmpAdminString"
_CcmeEphoneFastDialName_Object = MibTableColumn
ccmeEphoneFastDialName = _CcmeEphoneFastDialName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 45, 1, 3),
    _CcmeEphoneFastDialName_Type()
)
ccmeEphoneFastDialName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneFastDialName.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneFastDialName.setDescription("This object indicates the configured name associated with this fast dial E.164 phone extension number that is associated with this Cisco IP phone. When no name is associated, in that case this object will return a string length of zero.")
_CcmeEphoneBtnDNAssocConfTable_Object = MibTable
ccmeEphoneBtnDNAssocConfTable = _CcmeEphoneBtnDNAssocConfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 46)
)
if mibBuilder.loadTexts:
    ccmeEphoneBtnDNAssocConfTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneBtnDNAssocConfTable.setDescription("Information about all configured DN and button association for all IP phones.")
_CcmeEphoneBtnDNAssocConfEntry_Object = MibTableRow
ccmeEphoneBtnDNAssocConfEntry = _CcmeEphoneBtnDNAssocConfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 46, 1)
)
ccmeEphoneBtnDNAssocConfEntry.setIndexNames(
    (0, "CISCO-CCME-MIB", "ccmeEphoneTag"),
    (0, "CISCO-CCME-MIB", "ccmeEphoneButtonNumber"),
)
if mibBuilder.loadTexts:
    ccmeEphoneBtnDNAssocConfEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneBtnDNAssocConfEntry.setDescription("Information about a configured DN and button association entries for an IP phone. There is an entry in this table for each DN and button association that is configured on this device. An entry is deleted once the configuration is deleted from this device.")


class _CcmeEphoneButtonNumber_Type(Integer32):
    """Custom type ccmeEphoneButtonNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 20),
    )


_CcmeEphoneButtonNumber_Type.__name__ = "Integer32"
_CcmeEphoneButtonNumber_Object = MibTableColumn
ccmeEphoneButtonNumber = _CcmeEphoneButtonNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 46, 1, 1),
    _CcmeEphoneButtonNumber_Type()
)
ccmeEphoneButtonNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmeEphoneButtonNumber.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneButtonNumber.setDescription("The button number of an IP phone.")


class _CcmeEphoneOverlayDN_Type(SnmpAdminString):
    """Custom type ccmeEphoneOverlayDN based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CcmeEphoneOverlayDN_Type.__name__ = "SnmpAdminString"
_CcmeEphoneOverlayDN_Object = MibTableColumn
ccmeEphoneOverlayDN = _CcmeEphoneOverlayDN_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 46, 1, 2),
    _CcmeEphoneOverlayDN_Type()
)
ccmeEphoneOverlayDN.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneOverlayDN.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneOverlayDN.setDescription("This object indicates the overlay DN's configured for this button on this IP phone.")
_CcmeEphoneDnConfigTable_Object = MibTable
ccmeEphoneDnConfigTable = _CcmeEphoneDnConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 47)
)
if mibBuilder.loadTexts:
    ccmeEphoneDnConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnConfigTable.setDescription("A list of configured Ephone-DN's (Directory Number or extensions) for Cisco IP phone lines on this device.")
_CcmeEphoneDnConfigEntry_Object = MibTableRow
ccmeEphoneDnConfigEntry = _CcmeEphoneDnConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 47, 1)
)
ccmeEphoneDnConfigEntry.setIndexNames(
    (0, "CISCO-CCME-MIB", "ccmeEphoneDnTag"),
)
if mibBuilder.loadTexts:
    ccmeEphoneDnConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnConfigEntry.setDescription("Information about each configured extension/DN. There is an entry in this table for each Ephone DN configured on this device. In SRST (Survivable Remote Site Telephone) mode, an entry is created for each Ephone-DN automatically generated. An entry is deleted from this table if the Ephone-DN is un-configured on this device.")


class _CcmeEphoneDnTag_Type(Integer32):
    """Custom type ccmeEphoneDnTag based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 288),
    )


_CcmeEphoneDnTag_Type.__name__ = "Integer32"
_CcmeEphoneDnTag_Object = MibTableColumn
ccmeEphoneDnTag = _CcmeEphoneDnTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 47, 1, 1),
    _CcmeEphoneDnTag_Type()
)
ccmeEphoneDnTag.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmeEphoneDnTag.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnTag.setDescription("A unique sequence number that indicates an Cisco IP phone extension (ephone-dn) configured on this device.")


class _CcmeEphoneDnType_Type(Integer32):
    """Custom type ccmeEphoneDnType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("extension", 1),
          ("intercom", 2),
          ("paging", 3),
          ("moh", 4),
          ("mwi", 5),
          ("parkslot", 6),
          ("loopback", 7))
    )


_CcmeEphoneDnType_Type.__name__ = "Integer32"
_CcmeEphoneDnType_Object = MibTableColumn
ccmeEphoneDnType = _CcmeEphoneDnType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 47, 1, 2),
    _CcmeEphoneDnType_Type()
)
ccmeEphoneDnType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneDnType.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnType.setDescription("Extension type of the line. extension(1) - Cisco IP Phone line. intercom(2) - Part of pair of intercom line. paging(3) - type to receive audio pages. moh(4) - type to address MoH. mwi(5) - type to address MWI. parkslot(6) - type to address call park slot. loopback(7) - loopback directory number.")


class _CcmeEphoneDnMode_Type(Integer32):
    """Custom type ccmeEphoneDnMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("single", 1),
          ("dual", 2))
    )


_CcmeEphoneDnMode_Type.__name__ = "Integer32"
_CcmeEphoneDnMode_Object = MibTableColumn
ccmeEphoneDnMode = _CcmeEphoneDnMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 47, 1, 3),
    _CcmeEphoneDnMode_Type()
)
ccmeEphoneDnMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneDnMode.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnMode.setDescription("Mode of the line. single(1) - Single line mode. dual(2) - Dual line mode, that has one virtual voice port and two channels to handle two independent calls. This capacity allows call waiting, call transfer and conference functions within a single line (ephone-dn).")


class _CcmeEphoneDnPriNum_Type(SnmpAdminString):
    """Custom type ccmeEphoneDnPriNum based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CcmeEphoneDnPriNum_Type.__name__ = "SnmpAdminString"
_CcmeEphoneDnPriNum_Object = MibTableColumn
ccmeEphoneDnPriNum = _CcmeEphoneDnPriNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 47, 1, 4),
    _CcmeEphoneDnPriNum_Type()
)
ccmeEphoneDnPriNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneDnPriNum.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnPriNum.setReference("ITU-T E.164, Q.931 chapter 4.5.10")
if mibBuilder.loadTexts:
    ccmeEphoneDnPriNum.setDescription("Indicates the primary E.164 phone extension number that is associated with a line (ephone-dn) on this device. No primary number is associated as a default.")


class _CcmeEphoneDnSecNum_Type(SnmpAdminString):
    """Custom type ccmeEphoneDnSecNum based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CcmeEphoneDnSecNum_Type.__name__ = "SnmpAdminString"
_CcmeEphoneDnSecNum_Object = MibTableColumn
ccmeEphoneDnSecNum = _CcmeEphoneDnSecNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 47, 1, 5),
    _CcmeEphoneDnSecNum_Type()
)
ccmeEphoneDnSecNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneDnSecNum.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnSecNum.setReference("ITU-T E.164, Q.931 chapter 4.5.10")
if mibBuilder.loadTexts:
    ccmeEphoneDnSecNum.setDescription("Indicates the second E.164 phone extension number that is associated with a line (ephone-dn) on this device.")


class _CcmeEphoneDnName_Type(SnmpAdminString):
    """Custom type ccmeEphoneDnName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 30),
    )


_CcmeEphoneDnName_Type.__name__ = "SnmpAdminString"
_CcmeEphoneDnName_Object = MibTableColumn
ccmeEphoneDnName = _CcmeEphoneDnName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 47, 1, 6),
    _CcmeEphoneDnName_Type()
)
ccmeEphoneDnName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneDnName.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnName.setDescription("Indicates the name of the person associated with this extension (ephone-dn). If no specific name of person is associated with the IP phone, then this object will contain a zero-length string.")


class _CcmeEphoneDnLabel_Type(SnmpAdminString):
    """Custom type ccmeEphoneDnLabel based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 30),
    )


_CcmeEphoneDnLabel_Type.__name__ = "SnmpAdminString"
_CcmeEphoneDnLabel_Object = MibTableColumn
ccmeEphoneDnLabel = _CcmeEphoneDnLabel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 47, 1, 7),
    _CcmeEphoneDnLabel_Type()
)
ccmeEphoneDnLabel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneDnLabel.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnLabel.setDescription("Indicates the text string that is displayed on the Cisco IP phone console instead of the extension phone number.")


class _CcmeEphoneDnPriPref_Type(Integer32):
    """Custom type ccmeEphoneDnPriPref based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10),
    )


_CcmeEphoneDnPriPref_Type.__name__ = "Integer32"
_CcmeEphoneDnPriPref_Object = MibTableColumn
ccmeEphoneDnPriPref = _CcmeEphoneDnPriPref_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 47, 1, 8),
    _CcmeEphoneDnPriPref_Type()
)
ccmeEphoneDnPriPref.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneDnPriPref.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnPriPref.setDescription("This object shows the preference for the primary number associated with an extension. Range is from 0 to 10, where 0 is highest and 10 is lowest.")


class _CcmeEphoneDnSecPref_Type(Integer32):
    """Custom type ccmeEphoneDnSecPref based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10),
    )


_CcmeEphoneDnSecPref_Type.__name__ = "Integer32"
_CcmeEphoneDnSecPref_Object = MibTableColumn
ccmeEphoneDnSecPref = _CcmeEphoneDnSecPref_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 47, 1, 9),
    _CcmeEphoneDnSecPref_Type()
)
ccmeEphoneDnSecPref.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneDnSecPref.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnSecPref.setDescription("This object shows the preference for the secondary number associated with an extension. Range is from 0 to 10, where 0 is highest and 10 is lowest.")


class _CcmeEphoneDnCFBusyNum_Type(SnmpAdminString):
    """Custom type ccmeEphoneDnCFBusyNum based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CcmeEphoneDnCFBusyNum_Type.__name__ = "SnmpAdminString"
_CcmeEphoneDnCFBusyNum_Object = MibTableColumn
ccmeEphoneDnCFBusyNum = _CcmeEphoneDnCFBusyNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 47, 1, 10),
    _CcmeEphoneDnCFBusyNum_Type()
)
ccmeEphoneDnCFBusyNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneDnCFBusyNum.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnCFBusyNum.setReference("ITU-T E.164, Q.931 chapter 4.5.10")
if mibBuilder.loadTexts:
    ccmeEphoneDnCFBusyNum.setDescription("This object indicates the E.164 phone number to which calls are forwarded for all the incoming calls to busy extension. If no specific call forwarding phone number is associated with the IP phone, then this object will contain a zero-length string.")


class _CcmeEphoneDnCFAllNum_Type(SnmpAdminString):
    """Custom type ccmeEphoneDnCFAllNum based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CcmeEphoneDnCFAllNum_Type.__name__ = "SnmpAdminString"
_CcmeEphoneDnCFAllNum_Object = MibTableColumn
ccmeEphoneDnCFAllNum = _CcmeEphoneDnCFAllNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 47, 1, 11),
    _CcmeEphoneDnCFAllNum_Type()
)
ccmeEphoneDnCFAllNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneDnCFAllNum.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnCFAllNum.setReference("ITU-T E.164, Q.931 chapter 4.5.10")
if mibBuilder.loadTexts:
    ccmeEphoneDnCFAllNum.setDescription("Indicates the E.164 phone number to which calls are forwarded for all the incoming calls to an extension (ephone-dn). If no specific call forwarding all phone number is associated with the IP phone, then this object will contain a zero-length string.")


class _CcmeEphoneDnCFNoAnNum_Type(SnmpAdminString):
    """Custom type ccmeEphoneDnCFNoAnNum based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CcmeEphoneDnCFNoAnNum_Type.__name__ = "SnmpAdminString"
_CcmeEphoneDnCFNoAnNum_Object = MibTableColumn
ccmeEphoneDnCFNoAnNum = _CcmeEphoneDnCFNoAnNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 47, 1, 12),
    _CcmeEphoneDnCFNoAnNum_Type()
)
ccmeEphoneDnCFNoAnNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneDnCFNoAnNum.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnCFNoAnNum.setReference("ITU-T E.164, Q.931 chapter 4.5.10")
if mibBuilder.loadTexts:
    ccmeEphoneDnCFNoAnNum.setDescription("Indicates the E.164 phone number to which calls are forwarded for all the incoming calls to an extension (ephone-dn) that does not answer. If no specific call forwarding number when extension does not answer is associated, then this object will contain a zero-length string.")


class _CcmeEphoneDnCFNoAnTo_Type(Integer32):
    """Custom type ccmeEphoneDnCFNoAnTo based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(3, 60000),
    )


_CcmeEphoneDnCFNoAnTo_Type.__name__ = "Integer32"
_CcmeEphoneDnCFNoAnTo_Object = MibTableColumn
ccmeEphoneDnCFNoAnTo = _CcmeEphoneDnCFNoAnTo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 47, 1, 13),
    _CcmeEphoneDnCFNoAnTo_Type()
)
ccmeEphoneDnCFNoAnTo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneDnCFNoAnTo.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnCFNoAnTo.setUnits("seconds")
if mibBuilder.loadTexts:
    ccmeEphoneDnCFNoAnTo.setDescription("Indicates the duration that a call can ring with no answer before the call is forwarded to another extension/line/DN.")


class _CcmeEphoneDnMwiCapability_Type(Integer32):
    """Custom type ccmeEphoneDnMwiCapability based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("mwiOn", 1),
          ("mwiOff", 2),
          ("mwiOnoff", 3),
          ("mwiDisabled", 4))
    )


_CcmeEphoneDnMwiCapability_Type.__name__ = "Integer32"
_CcmeEphoneDnMwiCapability_Object = MibTableColumn
ccmeEphoneDnMwiCapability = _CcmeEphoneDnMwiCapability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 47, 1, 14),
    _CcmeEphoneDnMwiCapability_Type()
)
ccmeEphoneDnMwiCapability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneDnMwiCapability.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnMwiCapability.setDescription("Indicates the capability of an extension (ephone-dn) to process message-waiting indication (MWI) notification from an external voice-messaging systems. mwiOn - Extension can process MWI ON notifications using either the main or secondary phone number. mwiOff - Extension can process MWI OFF notifications using either the main or secondary phone number. mwiOnOff - Extension can process both MWI ON and OFF notifications using either the main or secondary phone number. mwiDisabled - MWI notifications are disabled on an extension.")
_CcmeEphoneDnHuntstop_Type = TruthValue
_CcmeEphoneDnHuntstop_Object = MibTableColumn
ccmeEphoneDnHuntstop = _CcmeEphoneDnHuntstop_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 47, 1, 15),
    _CcmeEphoneDnHuntstop_Type()
)
ccmeEphoneDnHuntstop.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneDnHuntstop.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnHuntstop.setDescription("Indicates the call hunting behavior for an extension (ephone-dn). If the value of this object is 'true', an incoming call does not roll over (hunt) to another ephone-dn if the called ephone-dn is busy or does not answer and a hunting strategy has been established that includes this ephone-dn.")
_CcmeEphoneDnHuntstopCh_Type = TruthValue
_CcmeEphoneDnHuntstopCh_Object = MibTableColumn
ccmeEphoneDnHuntstopCh = _CcmeEphoneDnHuntstopCh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 47, 1, 16),
    _CcmeEphoneDnHuntstopCh_Type()
)
ccmeEphoneDnHuntstopCh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneDnHuntstopCh.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnHuntstopCh.setDescription("Indicates the call hunting behavior for an extension (ephone-dn) channel. If this object is enabled on dual-line extensions, an incoming call does not roll over (hunt) to another channel if the first channel is busy or does not answer on this ephone-dn.")


class _CcmeEphoneDnHoldAltTo_Type(Integer32):
    """Custom type ccmeEphoneDnHoldAltTo based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 300),
    )


_CcmeEphoneDnHoldAltTo_Type.__name__ = "Integer32"
_CcmeEphoneDnHoldAltTo_Object = MibTableColumn
ccmeEphoneDnHoldAltTo = _CcmeEphoneDnHoldAltTo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 47, 1, 17),
    _CcmeEphoneDnHoldAltTo_Type()
)
ccmeEphoneDnHoldAltTo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneDnHoldAltTo.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnHoldAltTo.setUnits("seconds")
if mibBuilder.loadTexts:
    ccmeEphoneDnHoldAltTo.setDescription("Indicates time out for repeating audible alert notification when a call is on hold on a Cisco IP phone. Range is 15 to 300. By default hold alert feature is disabled. In such case, this object will return a zero value.")


class _CcmeEphoneDnHoldAltType_Type(Integer32):
    """Custom type ccmeEphoneDnHoldAltType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("idle", 1),
          ("originator", 2),
          ("shared", 3))
    )


_CcmeEphoneDnHoldAltType_Type.__name__ = "Integer32"
_CcmeEphoneDnHoldAltType_Object = MibTableColumn
ccmeEphoneDnHoldAltType = _CcmeEphoneDnHoldAltType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 47, 1, 18),
    _CcmeEphoneDnHoldAltType_Type()
)
ccmeEphoneDnHoldAltType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneDnHoldAltType.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnHoldAltType.setDescription("Indicates when hold alert audible notification will be repeated on a Cisco IP phone. idle(1) - Alerts only when the Cisco IP phone is idle. originator(2) - Alerts when the Cisco IP phone is idle or busy. shared(3) - Alerts only when the Cisco IP phone is idle but alerts all phones that share the line.")
_CcmeEphoneDnMwiSipSubscrEnabled_Type = TruthValue
_CcmeEphoneDnMwiSipSubscrEnabled_Object = MibTableColumn
ccmeEphoneDnMwiSipSubscrEnabled = _CcmeEphoneDnMwiSipSubscrEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 47, 1, 19),
    _CcmeEphoneDnMwiSipSubscrEnabled_Type()
)
ccmeEphoneDnMwiSipSubscrEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneDnMwiSipSubscrEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnMwiSipSubscrEnabled.setDescription("Indicates whether this extension (DN) in a Cisco CallManager Express system is subscribed to a SIP-based MWI server. 'true' indicates this extension can receive MWI from SIP-based MWI server. 'false' indicates extension is not subscribed to receive MWI.")


class _CcmeEphoneDnScriptName_Type(SnmpAdminString):
    """Custom type ccmeEphoneDnScriptName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CcmeEphoneDnScriptName_Type.__name__ = "SnmpAdminString"
_CcmeEphoneDnScriptName_Object = MibTableColumn
ccmeEphoneDnScriptName = _CcmeEphoneDnScriptName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 47, 1, 20),
    _CcmeEphoneDnScriptName_Type()
)
ccmeEphoneDnScriptName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneDnScriptName.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnScriptName.setDescription("Indicates the session-level IVR application script in Tool Command Language (TCL) for this extension (ephone-dn) in CCME system. By default no application script is selected for an extension and the object length in this case will return a string of zero length.")


class _CcmeNotificationEnable_Type(TruthValue):
    """Custom type ccmeNotificationEnable based on TruthValue"""
    defaultValue = 1


_CcmeNotificationEnable_Type.__name__ = "TruthValue"
_CcmeNotificationEnable_Object = MibScalar
ccmeNotificationEnable = _CcmeNotificationEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 48),
    _CcmeNotificationEnable_Type()
)
ccmeNotificationEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmeNotificationEnable.setStatus("current")
if mibBuilder.loadTexts:
    ccmeNotificationEnable.setDescription("This variable indicates whether the system produces the Cisco CallManager Express notifications. When this variable is 'true', generation of CCME notifications are enabled. When this variable is 'false', generation of CCME notifications is disabled.")


class _CcmeSysTrapSeverity_Type(Integer32):
    """Custom type ccmeSysTrapSeverity based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("clear", 1),
          ("minor", 2),
          ("major", 3))
    )


_CcmeSysTrapSeverity_Type.__name__ = "Integer32"
_CcmeSysTrapSeverity_Object = MibScalar
ccmeSysTrapSeverity = _CcmeSysTrapSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 49),
    _CcmeSysTrapSeverity_Type()
)
ccmeSysTrapSeverity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeSysTrapSeverity.setStatus("current")
if mibBuilder.loadTexts:
    ccmeSysTrapSeverity.setDescription("The internally-defined severity of the particular alarm condition, associated with the most recent notification. A subsequent event in which the alarm condition changes from its failed state back to a 'normal' state has a severity of 'clear'.")
_CcmeSysNotificationReason_Type = SnmpAdminString
_CcmeSysNotificationReason_Object = MibScalar
ccmeSysNotificationReason = _CcmeSysNotificationReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 50),
    _CcmeSysNotificationReason_Type()
)
ccmeSysNotificationReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeSysNotificationReason.setStatus("current")
if mibBuilder.loadTexts:
    ccmeSysNotificationReason.setDescription("The internally-defined failure cause of the particular alarm condition, associated with the most recent trap.")


class _CcmeEphoneUnRegThreshold_Type(Integer32):
    """Custom type ccmeEphoneUnRegThreshold based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 120),
    )


_CcmeEphoneUnRegThreshold_Type.__name__ = "Integer32"
_CcmeEphoneUnRegThreshold_Object = MibScalar
ccmeEphoneUnRegThreshold = _CcmeEphoneUnRegThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 51),
    _CcmeEphoneUnRegThreshold_Type()
)
ccmeEphoneUnRegThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmeEphoneUnRegThreshold.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneUnRegThreshold.setDescription("This variable sets the threshold to limit the unregistration trap notification.")


class _CcmeEphoneTrapReason_Type(SnmpAdminString):
    """Custom type ccmeEphoneTrapReason based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CcmeEphoneTrapReason_Type.__name__ = "SnmpAdminString"
_CcmeEphoneTrapReason_Object = MibScalar
ccmeEphoneTrapReason = _CcmeEphoneTrapReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 52),
    _CcmeEphoneTrapReason_Type()
)
ccmeEphoneTrapReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneTrapReason.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneTrapReason.setDescription("The internally-defined failure cause of the particular alarm condition, associated with the most recent Ephone trap.")


class _CcmeUserAutoLogoutTo_Type(Integer32):
    """Custom type ccmeUserAutoLogoutTo based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 120),
    )


_CcmeUserAutoLogoutTo_Type.__name__ = "Integer32"
_CcmeUserAutoLogoutTo_Object = MibScalar
ccmeUserAutoLogoutTo = _CcmeUserAutoLogoutTo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 53),
    _CcmeUserAutoLogoutTo_Type()
)
ccmeUserAutoLogoutTo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeUserAutoLogoutTo.setStatus("current")
if mibBuilder.loadTexts:
    ccmeUserAutoLogoutTo.setUnits("minutes")
if mibBuilder.loadTexts:
    ccmeUserAutoLogoutTo.setDescription("Indicates the length of time before the users of IP phones in a Cisco CallManager Express system are automatically logged out.")
_CcmeUserLoginDeactivateTime_Type = SnmpAdminString
_CcmeUserLoginDeactivateTime_Object = MibScalar
ccmeUserLoginDeactivateTime = _CcmeUserLoginDeactivateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 54),
    _CcmeUserLoginDeactivateTime_Type()
)
ccmeUserLoginDeactivateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeUserLoginDeactivateTime.setStatus("current")
if mibBuilder.loadTexts:
    ccmeUserLoginDeactivateTime.setDescription("Indicates the specified time of day when user logins for all IP phones are deactivated.")
_CcmeMwiSipServerIpAddress_Type = InetAddress
_CcmeMwiSipServerIpAddress_Object = MibScalar
ccmeMwiSipServerIpAddress = _CcmeMwiSipServerIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 55),
    _CcmeMwiSipServerIpAddress_Type()
)
ccmeMwiSipServerIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeMwiSipServerIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccmeMwiSipServerIpAddress.setDescription("Indicates the designated IP address to an external SIP based message-waiting indication (MWI) server. The type of this address is determined by the value of the ccmeSysIPAddressType object.")


class _CcmeMwiSipServerTransportType_Type(Integer32):
    """Custom type ccmeMwiSipServerTransportType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("tcp", 1),
          ("udp", 2))
    )


_CcmeMwiSipServerTransportType_Type.__name__ = "Integer32"
_CcmeMwiSipServerTransportType_Object = MibScalar
ccmeMwiSipServerTransportType = _CcmeMwiSipServerTransportType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 56),
    _CcmeMwiSipServerTransportType_Type()
)
ccmeMwiSipServerTransportType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeMwiSipServerTransportType.setStatus("current")
if mibBuilder.loadTexts:
    ccmeMwiSipServerTransportType.setDescription("Indicates the transport layer protocol used to connect external SIP-based message-waiting indication (MWI) server. tcp(1) - TCP as transport layer protocol. udp(2) - UDP as transport layer protocol.")


class _CcmeMwiSipServerPortNumber_Type(InetPortNumber):
    """Custom type ccmeMwiSipServerPortNumber based on InetPortNumber"""
    defaultValue = 5060

    subtypeSpec = InetPortNumber.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(2000, 9999),
    )


_CcmeMwiSipServerPortNumber_Type.__name__ = "InetPortNumber"
_CcmeMwiSipServerPortNumber_Object = MibScalar
ccmeMwiSipServerPortNumber = _CcmeMwiSipServerPortNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 57),
    _CcmeMwiSipServerPortNumber_Type()
)
ccmeMwiSipServerPortNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeMwiSipServerPortNumber.setStatus("current")
if mibBuilder.loadTexts:
    ccmeMwiSipServerPortNumber.setDescription("Indicates the port number for the message-waiting indication (MWI) server.")
_CcmeMwiSipServerRegE164Enabled_Type = TruthValue
_CcmeMwiSipServerRegE164Enabled_Object = MibScalar
ccmeMwiSipServerRegE164Enabled = _CcmeMwiSipServerRegE164Enabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 58),
    _CcmeMwiSipServerRegE164Enabled_Type()
)
ccmeMwiSipServerRegE164Enabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeMwiSipServerRegE164Enabled.setStatus("current")
if mibBuilder.loadTexts:
    ccmeMwiSipServerRegE164Enabled.setDescription("Indicates whether E.164 number is registered with SIP proxy or Registrar rather than an extension number. 'true' indicates E.164 is registered. 'false' indicates extension number is registered.")
_CcmeMwiSipSvrUnsolicitedEnabled_Type = TruthValue
_CcmeMwiSipSvrUnsolicitedEnabled_Object = MibScalar
ccmeMwiSipSvrUnsolicitedEnabled = _CcmeMwiSipSvrUnsolicitedEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 59),
    _CcmeMwiSipSvrUnsolicitedEnabled_Type()
)
ccmeMwiSipSvrUnsolicitedEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeMwiSipSvrUnsolicitedEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ccmeMwiSipSvrUnsolicitedEnabled.setDescription("Indicates whether SIP NOTIFY for MWI is sent without a SUBSCRIBE from the Cisco CallManager Express. 'true' indicates SIP NOTIFY is sent without SIP SUBSCRIBE. 'false' indicates solicited NOTIFY is sent.")
_CcmeCorConfTable_Object = MibTable
ccmeCorConfTable = _CcmeCorConfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 60)
)
if mibBuilder.loadTexts:
    ccmeCorConfTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmeCorConfTable.setDescription("A list of Class of Restriction (COR) configured on this device.")
_CcmeCorConfEntry_Object = MibTableRow
ccmeCorConfEntry = _CcmeCorConfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 60, 1)
)
ccmeCorConfEntry.setIndexNames(
    (0, "CISCO-CCME-MIB", "ccmeCorTableIndex"),
)
if mibBuilder.loadTexts:
    ccmeCorConfEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmeCorConfEntry.setDescription("Information about a Class of restriction (COR) configured entry. There is an entry for each COR configured on this device. An entry is deleted if the COR is removed from configuration.")
_CcmeCorTableIndex_Type = Unsigned32
_CcmeCorTableIndex_Object = MibTableColumn
ccmeCorTableIndex = _CcmeCorTableIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 60, 1, 1),
    _CcmeCorTableIndex_Type()
)
ccmeCorTableIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmeCorTableIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmeCorTableIndex.setDescription("An arbitrary and unique index for this CcmeCorConfEntry.")
_CcmeCorTag_Type = Unsigned32
_CcmeCorTag_Object = MibTableColumn
ccmeCorTag = _CcmeCorTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 60, 1, 2),
    _CcmeCorTag_Type()
)
ccmeCorTag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeCorTag.setStatus("current")
if mibBuilder.loadTexts:
    ccmeCorTag.setDescription("Indicates the tag number. If ccmeEnabled object is 'true' for Cisco CallManager Express Mode then this object indicates the ephone-dn tag under which the COR was configured. If csrstEnabled object is 'true' for Cisco Survivable Remote Site Telephony (SRST) mode, then this object indicates the COR list identifier configured under SRST configuration or Voice Registrar configuration.")
_CcmeCorListName_Type = SnmpAdminString
_CcmeCorListName_Object = MibTableColumn
ccmeCorListName = _CcmeCorListName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 60, 1, 3),
    _CcmeCorListName_Type()
)
ccmeCorListName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeCorListName.setStatus("current")
if mibBuilder.loadTexts:
    ccmeCorListName.setDescription("Indicates the COR list name configured on this device.")


class _CcmeCorScope_Type(Integer32):
    """Custom type ccmeCorScope based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("ccme", 1),
          ("srstSccp", 2),
          ("srstSip", 3))
    )


_CcmeCorScope_Type.__name__ = "Integer32"
_CcmeCorScope_Object = MibTableColumn
ccmeCorScope = _CcmeCorScope_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 60, 1, 4),
    _CcmeCorScope_Type()
)
ccmeCorScope.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeCorScope.setStatus("current")
if mibBuilder.loadTexts:
    ccmeCorScope.setDescription("Indicates the scope of this COR list for a list of associated dial-peers. ccme(1) - indicates this COR is applicable to the dial-peer associated with ciscoCorTag Ephone-DN object. srstSccp(2) - indicates this COR is applicable to all the dynamically created dial-peers under SCCP SRST mode. srstSip(3) - indicates this COR is applicable to all the SIP SRST dial-peers that belong to a specified voice registrar pool indicated by ciscoCorVoiceRegPoolNumber object.")


class _CcmeCorDirection_Type(Integer32):
    """Custom type ccmeCorDirection based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("incoming", 1),
          ("outgoing", 2))
    )


_CcmeCorDirection_Type.__name__ = "Integer32"
_CcmeCorDirection_Object = MibTableColumn
ccmeCorDirection = _CcmeCorDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 60, 1, 5),
    _CcmeCorDirection_Type()
)
ccmeCorDirection.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeCorDirection.setStatus("current")
if mibBuilder.loadTexts:
    ccmeCorDirection.setDescription("Indicates whether the COR will be used by incoming or outgoing dial peers.")
_CcmeCorStartingNumber_Type = SnmpAdminString
_CcmeCorStartingNumber_Object = MibTableColumn
ccmeCorStartingNumber = _CcmeCorStartingNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 60, 1, 6),
    _CcmeCorStartingNumber_Type()
)
ccmeCorStartingNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeCorStartingNumber.setStatus("current")
if mibBuilder.loadTexts:
    ccmeCorStartingNumber.setDescription("Indicates the starting number of a range of directory numbers for a COR list configured on this device.")
_CcmeCorEndingNumber_Type = SnmpAdminString
_CcmeCorEndingNumber_Object = MibTableColumn
ccmeCorEndingNumber = _CcmeCorEndingNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 60, 1, 7),
    _CcmeCorEndingNumber_Type()
)
ccmeCorEndingNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeCorEndingNumber.setStatus("current")
if mibBuilder.loadTexts:
    ccmeCorEndingNumber.setDescription("Indicates the ending number of a range of directory numbers for a COR list configured on this device.")
_CcmeCorVoiceRegPoolNumber_Type = Unsigned32
_CcmeCorVoiceRegPoolNumber_Object = MibTableColumn
ccmeCorVoiceRegPoolNumber = _CcmeCorVoiceRegPoolNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 60, 1, 8),
    _CcmeCorVoiceRegPoolNumber_Type()
)
ccmeCorVoiceRegPoolNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeCorVoiceRegPoolNumber.setStatus("current")
if mibBuilder.loadTexts:
    ccmeCorVoiceRegPoolNumber.setDescription("Indicates the voice registrar pool number under which this COR list is applied.")
_CcmeCorListDefaultEnabled_Type = TruthValue
_CcmeCorListDefaultEnabled_Object = MibTableColumn
ccmeCorListDefaultEnabled = _CcmeCorListDefaultEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 60, 1, 9),
    _CcmeCorListDefaultEnabled_Type()
)
ccmeCorListDefaultEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeCorListDefaultEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ccmeCorListDefaultEnabled.setDescription("Indicates whether the default COR list is enabled or disabled for this COR entry. 'true' indicates this COR list assumes behavior of a pre-defined default COR list. 'false' indicates default COR list is not applied.")
_CcmeLoopbackDnConfTable_Object = MibTable
ccmeLoopbackDnConfTable = _CcmeLoopbackDnConfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 61)
)
if mibBuilder.loadTexts:
    ccmeLoopbackDnConfTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmeLoopbackDnConfTable.setDescription("A list of loopback DN's (lines) configured on this device.")
_CcmeLoopbackDnConfEntry_Object = MibTableRow
ccmeLoopbackDnConfEntry = _CcmeLoopbackDnConfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 61, 1)
)
ccmeLoopbackDnConfEntry.setIndexNames(
    (0, "CISCO-CCME-MIB", "ccmeLoopbackDnTag"),
)
if mibBuilder.loadTexts:
    ccmeLoopbackDnConfEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmeLoopbackDnConfEntry.setDescription("Information about a loopback DN configured on this device. There is an entry created for each loopback DN configured on this device. An entry is deleted if the loopback DN is removed from this device configuration.")
_CcmeLoopbackDnTag_Type = Unsigned32
_CcmeLoopbackDnTag_Object = MibTableColumn
ccmeLoopbackDnTag = _CcmeLoopbackDnTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 61, 1, 1),
    _CcmeLoopbackDnTag_Type()
)
ccmeLoopbackDnTag.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmeLoopbackDnTag.setStatus("current")
if mibBuilder.loadTexts:
    ccmeLoopbackDnTag.setDescription("A unique sequence number that identifies the ephone-dn loopback pairs in this device.")


class _CcmeLoopbackDnforward_Type(Unsigned32):
    """Custom type ccmeLoopbackDnforward based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_CcmeLoopbackDnforward_Type.__name__ = "Unsigned32"
_CcmeLoopbackDnforward_Object = MibTableColumn
ccmeLoopbackDnforward = _CcmeLoopbackDnforward_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 61, 1, 2),
    _CcmeLoopbackDnforward_Type()
)
ccmeLoopbackDnforward.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeLoopbackDnforward.setStatus("current")
if mibBuilder.loadTexts:
    ccmeLoopbackDnforward.setDescription("Indicates the number of digits in the original called number that will be forwarded to the other phone-dn in the loopback-dn pair.")


class _CcmeLoopbackDnStrip_Type(Unsigned32):
    """Custom type ccmeLoopbackDnStrip based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_CcmeLoopbackDnStrip_Type.__name__ = "Unsigned32"
_CcmeLoopbackDnStrip_Object = MibTableColumn
ccmeLoopbackDnStrip = _CcmeLoopbackDnStrip_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 61, 1, 3),
    _CcmeLoopbackDnStrip_Type()
)
ccmeLoopbackDnStrip.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeLoopbackDnStrip.setStatus("current")
if mibBuilder.loadTexts:
    ccmeLoopbackDnStrip.setDescription("Indicates the number of leading digits that will be stripped from the original called number that will be forwarded to the other phone-dn in the loopback-dn pair.")
_CcmeLoopbackDnPrefix_Type = SnmpAdminString
_CcmeLoopbackDnPrefix_Object = MibTableColumn
ccmeLoopbackDnPrefix = _CcmeLoopbackDnPrefix_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 61, 1, 4),
    _CcmeLoopbackDnPrefix_Type()
)
ccmeLoopbackDnPrefix.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeLoopbackDnPrefix.setStatus("current")
if mibBuilder.loadTexts:
    ccmeLoopbackDnPrefix.setDescription("Indicates the string of digits that will be added in the front of the forwarded called number.")
_CcmeLoopbackDnSuffix_Type = SnmpAdminString
_CcmeLoopbackDnSuffix_Object = MibTableColumn
ccmeLoopbackDnSuffix = _CcmeLoopbackDnSuffix_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 61, 1, 5),
    _CcmeLoopbackDnSuffix_Type()
)
ccmeLoopbackDnSuffix.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeLoopbackDnSuffix.setStatus("current")
if mibBuilder.loadTexts:
    ccmeLoopbackDnSuffix.setDescription("Indicates the string of digits that will be added in the end of the forwarded called number.")


class _CcmeLoopbackDnRetryTo_Type(Integer32):
    """Custom type ccmeLoopbackDnRetryTo based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 32767),
    )


_CcmeLoopbackDnRetryTo_Type.__name__ = "Integer32"
_CcmeLoopbackDnRetryTo_Object = MibTableColumn
ccmeLoopbackDnRetryTo = _CcmeLoopbackDnRetryTo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 61, 1, 6),
    _CcmeLoopbackDnRetryTo_Type()
)
ccmeLoopbackDnRetryTo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeLoopbackDnRetryTo.setStatus("current")
if mibBuilder.loadTexts:
    ccmeLoopbackDnRetryTo.setUnits("seconds")
if mibBuilder.loadTexts:
    ccmeLoopbackDnRetryTo.setDescription("Indicates the number of seconds to wait before retrying the loopback target when it is busy or unavailable. A zero-value indicates that retry is disabled and appropriate call-progress tones are passed to the call originator.")
_CcmeLoopbackDnAutoCon_Type = TruthValue
_CcmeLoopbackDnAutoCon_Object = MibTableColumn
ccmeLoopbackDnAutoCon = _CcmeLoopbackDnAutoCon_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 61, 1, 7),
    _CcmeLoopbackDnAutoCon_Type()
)
ccmeLoopbackDnAutoCon.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeLoopbackDnAutoCon.setStatus("current")
if mibBuilder.loadTexts:
    ccmeLoopbackDnAutoCon.setDescription("Indicates whether the automatic connection capability for the call during far-end alert. 'true' indicates call is immediately connected and in-band alerting is provided while waiting for the far-end destination to answer. 'false' indicates automatic connection is disabled.")


class _CcmeLoopbackDnCodec_Type(Integer32):
    """Custom type ccmeLoopbackDnCodec based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("g711alaw", 1),
          ("g711ulaw", 2),
          ("default", 3))
    )


_CcmeLoopbackDnCodec_Type.__name__ = "Integer32"
_CcmeLoopbackDnCodec_Object = MibTableColumn
ccmeLoopbackDnCodec = _CcmeLoopbackDnCodec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 61, 1, 8),
    _CcmeLoopbackDnCodec_Type()
)
ccmeLoopbackDnCodec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeLoopbackDnCodec.setStatus("current")
if mibBuilder.loadTexts:
    ccmeLoopbackDnCodec.setDescription("The codec type applied to the calls that pass through the loopback-dn. g711alaw(1) - indicates the G.711 a-law is applied. g711ulaw(2) - indicates the G.711 mu-law is applied. Option 1 and 2 overrides the G.711 codec type that is negotiated for the call and provides mu-law to a-law conversion if needed. default(3) - indicates the Real-Time Transport Protocol (RTP) voice packets are passed through the loopback-dn without considering the G.711 coding type negotiated for the calls.")
_CcmeIntercomDnConfTable_Object = MibTable
ccmeIntercomDnConfTable = _CcmeIntercomDnConfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 62)
)
if mibBuilder.loadTexts:
    ccmeIntercomDnConfTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmeIntercomDnConfTable.setDescription("A list of intercom DN's (lines) configured on this device.")
_CcmeIntercomDnConfEntry_Object = MibTableRow
ccmeIntercomDnConfEntry = _CcmeIntercomDnConfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 62, 1)
)
ccmeIntercomDnConfEntry.setIndexNames(
    (0, "CISCO-CCME-MIB", "ccmeIntercomDnTag"),
)
if mibBuilder.loadTexts:
    ccmeIntercomDnConfEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmeIntercomDnConfEntry.setDescription("Information about a intercom DN configured on this device. There is an entry created for each intercom DN configured on this device. An entry is deleted if the intercom DN is removed from this device configuration.")
_CcmeIntercomDnTag_Type = Unsigned32
_CcmeIntercomDnTag_Object = MibTableColumn
ccmeIntercomDnTag = _CcmeIntercomDnTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 62, 1, 1),
    _CcmeIntercomDnTag_Type()
)
ccmeIntercomDnTag.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmeIntercomDnTag.setStatus("current")
if mibBuilder.loadTexts:
    ccmeIntercomDnTag.setDescription("Indicates Ephone-DN (line) tag number under which this Intercom was configured.")
_CcmeIntercomDnExtensionNum_Type = SnmpAdminString
_CcmeIntercomDnExtensionNum_Object = MibTableColumn
ccmeIntercomDnExtensionNum = _CcmeIntercomDnExtensionNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 62, 1, 2),
    _CcmeIntercomDnExtensionNum_Type()
)
ccmeIntercomDnExtensionNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeIntercomDnExtensionNum.setStatus("current")
if mibBuilder.loadTexts:
    ccmeIntercomDnExtensionNum.setDescription("Indicates the telephone number to which intercom calls are placed.")
_CcmeIntercomDnBargeInEnabled_Type = TruthValue
_CcmeIntercomDnBargeInEnabled_Object = MibTableColumn
ccmeIntercomDnBargeInEnabled = _CcmeIntercomDnBargeInEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 62, 1, 3),
    _CcmeIntercomDnBargeInEnabled_Type()
)
ccmeIntercomDnBargeInEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeIntercomDnBargeInEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ccmeIntercomDnBargeInEnabled.setDescription("Indicates whether the inbound intercom calls behavior when existing call is active. 'true' indicates inbound intercom calls force the existing call into call-hold state and allows the intercom call to be answered immediately. 'false' indicates inbound intercom calls don't barge-in the existing calls.")
_CcmeIntercomDnAutoAnsEnabled_Type = TruthValue
_CcmeIntercomDnAutoAnsEnabled_Object = MibTableColumn
ccmeIntercomDnAutoAnsEnabled = _CcmeIntercomDnAutoAnsEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 62, 1, 4),
    _CcmeIntercomDnAutoAnsEnabled_Type()
)
ccmeIntercomDnAutoAnsEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeIntercomDnAutoAnsEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ccmeIntercomDnAutoAnsEnabled.setDescription("Indicates whether the auto-answer feature is applied to this EPhone-DN. 'true' indicates auto-answer feature is enabled. 'false' indicates auto-answer feature is disabled. This indicates the Ephone-DN a connection that resembles a private line, automatic ringdown (PLAR).")
_CcmeIntercomDnLabel_Type = SnmpAdminString
_CcmeIntercomDnLabel_Object = MibTableColumn
ccmeIntercomDnLabel = _CcmeIntercomDnLabel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 62, 1, 5),
    _CcmeIntercomDnLabel_Type()
)
ccmeIntercomDnLabel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeIntercomDnLabel.setStatus("current")
if mibBuilder.loadTexts:
    ccmeIntercomDnLabel.setDescription("Indicates the label for the intercom configured on this device.")
_CcmeMohMulticastIpAddress_Type = InetAddress
_CcmeMohMulticastIpAddress_Object = MibScalar
ccmeMohMulticastIpAddress = _CcmeMohMulticastIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 63),
    _CcmeMohMulticastIpAddress_Type()
)
ccmeMohMulticastIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeMohMulticastIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccmeMohMulticastIpAddress.setDescription("This object indicates the destination IP address for multicast of the Music-on-hold audio stream. The type of this address is determined by the value of the ccmeSysIPAddressType object.")
_CcmeMohMulticastPortNumber_Type = InetPortNumber
_CcmeMohMulticastPortNumber_Object = MibScalar
ccmeMohMulticastPortNumber = _CcmeMohMulticastPortNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 64),
    _CcmeMohMulticastPortNumber_Type()
)
ccmeMohMulticastPortNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeMohMulticastPortNumber.setStatus("current")
if mibBuilder.loadTexts:
    ccmeMohMulticastPortNumber.setDescription("This object indicates the media port for multicast of the Music-oh-hold audio stream.")
_CcmeMohMulticastRoute_Type = SnmpAdminString
_CcmeMohMulticastRoute_Object = MibScalar
ccmeMohMulticastRoute = _CcmeMohMulticastRoute_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 65),
    _CcmeMohMulticastRoute_Type()
)
ccmeMohMulticastRoute.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeMohMulticastRoute.setStatus("current")
if mibBuilder.loadTexts:
    ccmeMohMulticastRoute.setDescription("Indicates a string of IP addresses, each separate by other by a space, over which Music-oh-hold IP multicast packets are transmitted.")
_CcmeMohFlashMulticastIPAddrType_Type = InetAddressType
_CcmeMohFlashMulticastIPAddrType_Object = MibScalar
ccmeMohFlashMulticastIPAddrType = _CcmeMohFlashMulticastIPAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 66),
    _CcmeMohFlashMulticastIPAddrType_Type()
)
ccmeMohFlashMulticastIPAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeMohFlashMulticastIPAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ccmeMohFlashMulticastIPAddrType.setDescription("Address type of ccmeMohFlashMulticastIPAddr. Only IPv4 and IPv6 addresses are expected.")
_CcmeMohMulticastIpAddressType_Type = InetAddressType
_CcmeMohMulticastIpAddressType_Object = MibScalar
ccmeMohMulticastIpAddressType = _CcmeMohMulticastIpAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 67),
    _CcmeMohMulticastIpAddressType_Type()
)
ccmeMohMulticastIpAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeMohMulticastIpAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ccmeMohMulticastIpAddressType.setDescription("Address type of ccmeMohMulticastIpAddress. Only IPv4 and IPv6 addresses are expected.")
_CcmeEMUserDirNumConfTable_Object = MibTable
ccmeEMUserDirNumConfTable = _CcmeEMUserDirNumConfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 68)
)
if mibBuilder.loadTexts:
    ccmeEMUserDirNumConfTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEMUserDirNumConfTable.setDescription("A list of Directory Number or extensions configured under user profile which are downloaded to Cisco IP extension mobility phones when an user log into it using this user profile.")
_CcmeEMUserDirNumConfEntry_Object = MibTableRow
ccmeEMUserDirNumConfEntry = _CcmeEMUserDirNumConfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 68, 1)
)
ccmeEMUserDirNumConfEntry.setIndexNames(
    (0, "CISCO-CCME-MIB", "ccmEMUserProfileDirNumIndex"),
    (0, "CISCO-CCME-MIB", "ccmeEMUserDirNumTag"),
)
if mibBuilder.loadTexts:
    ccmeEMUserDirNumConfEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEMUserDirNumConfEntry.setDescription("Information about each directory number configured under user profile to be downloaded to an extension mobility IP phone when an user logs into it using this user profile. There is an entry in this table for each line on the logged in ephone.")


class _CcmEMUserProfileDirNumIndex_Type(Integer32):
    """Custom type ccmEMUserProfileDirNumIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_CcmEMUserProfileDirNumIndex_Type.__name__ = "Integer32"
_CcmEMUserProfileDirNumIndex_Object = MibTableColumn
ccmEMUserProfileDirNumIndex = _CcmEMUserProfileDirNumIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 68, 1, 1),
    _CcmEMUserProfileDirNumIndex_Type()
)
ccmEMUserProfileDirNumIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmEMUserProfileDirNumIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmEMUserProfileDirNumIndex.setDescription("A number that uniquely identifies an Extension Mobility user profile.")


class _CcmeEMUserDirNumTag_Type(Integer32):
    """Custom type ccmeEMUserDirNumTag based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_CcmeEMUserDirNumTag_Type.__name__ = "Integer32"
_CcmeEMUserDirNumTag_Object = MibTableColumn
ccmeEMUserDirNumTag = _CcmeEMUserDirNumTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 68, 1, 2),
    _CcmeEMUserDirNumTag_Type()
)
ccmeEMUserDirNumTag.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmeEMUserDirNumTag.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEMUserDirNumTag.setDescription("A number that uniquely identifies a directory number entry.")
_CcmeEMUserDirNum_Type = CcmeDigitPatternString
_CcmeEMUserDirNum_Object = MibTableColumn
ccmeEMUserDirNum = _CcmeEMUserDirNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 68, 1, 3),
    _CcmeEMUserDirNum_Type()
)
ccmeEMUserDirNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEMUserDirNum.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEMUserDirNum.setDescription("This object indicates the E.164 phone diretory or extension number which is downloaded to a line on the extension mobility phone when an user logs into it.")


class _CcmeEMUserDirNumOverlay_Type(SnmpAdminString):
    """Custom type ccmeEMUserDirNumOverlay based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CcmeEMUserDirNumOverlay_Type.__name__ = "SnmpAdminString"
_CcmeEMUserDirNumOverlay_Object = MibTableColumn
ccmeEMUserDirNumOverlay = _CcmeEMUserDirNumOverlay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 68, 1, 4),
    _CcmeEMUserDirNumOverlay_Type()
)
ccmeEMUserDirNumOverlay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEMUserDirNumOverlay.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEMUserDirNumOverlay.setDescription("This object indicates the overlay directory number configured for this line under this user profile.")
_CcmeEMLogoutDirNumConfTable_Object = MibTable
ccmeEMLogoutDirNumConfTable = _CcmeEMLogoutDirNumConfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 69)
)
if mibBuilder.loadTexts:
    ccmeEMLogoutDirNumConfTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEMLogoutDirNumConfTable.setDescription("A list of Directory Number or extensions configured under logout profile which are downloaded to Cisco IP extension mobility phones when an user log out or no one is logged in.")
_CcmeEMLogoutDirNumConfEntry_Object = MibTableRow
ccmeEMLogoutDirNumConfEntry = _CcmeEMLogoutDirNumConfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 69, 1)
)
ccmeEMLogoutDirNumConfEntry.setIndexNames(
    (0, "CISCO-CCME-MIB", "ccmEMLogOutProfileDirNumIndex"),
    (0, "CISCO-CCME-MIB", "ccmeEMLogoutDirNumTag"),
)
if mibBuilder.loadTexts:
    ccmeEMLogoutDirNumConfEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEMLogoutDirNumConfEntry.setDescription("Information about each directory number configured under logout profile to be downloaded to an extension mobility IP phone at logout state. There is an entry in this table for each line on the ephone at logout state. There is an entry in this table for each logout profile.")


class _CcmEMLogOutProfileDirNumIndex_Type(Integer32):
    """Custom type ccmEMLogOutProfileDirNumIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_CcmEMLogOutProfileDirNumIndex_Type.__name__ = "Integer32"
_CcmEMLogOutProfileDirNumIndex_Object = MibTableColumn
ccmEMLogOutProfileDirNumIndex = _CcmEMLogOutProfileDirNumIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 69, 1, 1),
    _CcmEMLogOutProfileDirNumIndex_Type()
)
ccmEMLogOutProfileDirNumIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmEMLogOutProfileDirNumIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmEMLogOutProfileDirNumIndex.setDescription("A number that uniquely identifies an Extension Mobility logout profile.")


class _CcmeEMLogoutDirNumTag_Type(Integer32):
    """Custom type ccmeEMLogoutDirNumTag based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_CcmeEMLogoutDirNumTag_Type.__name__ = "Integer32"
_CcmeEMLogoutDirNumTag_Object = MibTableColumn
ccmeEMLogoutDirNumTag = _CcmeEMLogoutDirNumTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 69, 1, 2),
    _CcmeEMLogoutDirNumTag_Type()
)
ccmeEMLogoutDirNumTag.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmeEMLogoutDirNumTag.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEMLogoutDirNumTag.setDescription("A number that uniquely identifies a directory number entry.")
_CcmeEMLogoutDirNum_Type = CcmeDigitPatternString
_CcmeEMLogoutDirNum_Object = MibTableColumn
ccmeEMLogoutDirNum = _CcmeEMLogoutDirNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 69, 1, 3),
    _CcmeEMLogoutDirNum_Type()
)
ccmeEMLogoutDirNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEMLogoutDirNum.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEMLogoutDirNum.setDescription("This object indicates the E.164 phone diretory or extension number which is downloaded to a line on the extension mobility phone at the logout state.")


class _CcmeEMLogoutDirNumOverlay_Type(SnmpAdminString):
    """Custom type ccmeEMLogoutDirNumOverlay based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CcmeEMLogoutDirNumOverlay_Type.__name__ = "SnmpAdminString"
_CcmeEMLogoutDirNumOverlay_Object = MibTableColumn
ccmeEMLogoutDirNumOverlay = _CcmeEMLogoutDirNumOverlay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 1, 69, 1, 4),
    _CcmeEMLogoutDirNumOverlay_Type()
)
ccmeEMLogoutDirNumOverlay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEMLogoutDirNumOverlay.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEMLogoutDirNumOverlay.setDescription("This object indicates the overlay directory number configured for this line under this logout profile.")
_CcmeActiveStats_ObjectIdentity = ObjectIdentity
ccmeActiveStats = _CcmeActiveStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 2)
)
_CcmeEphoneCallLegs_Type = Gauge32
_CcmeEphoneCallLegs_Object = MibScalar
ccmeEphoneCallLegs = _CcmeEphoneCallLegs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 2, 1),
    _CcmeEphoneCallLegs_Type()
)
ccmeEphoneCallLegs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneCallLegs.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneCallLegs.setDescription("Indicates the active number of call legs contributed from the Cisco IP Phones and TAPI clients interacting with this device at this instance.")
_CcmeEphoneTot_Type = Counter32
_CcmeEphoneTot_Object = MibScalar
ccmeEphoneTot = _CcmeEphoneTot_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 2, 2),
    _CcmeEphoneTot_Type()
)
ccmeEphoneTot.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneTot.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneTot.setDescription("Indicates the total number of Cisco IP phones (Ephones) seen by this device since the last reset.")
_CcmeEphoneTotRegistered_Type = Gauge32
_CcmeEphoneTotRegistered_Object = MibScalar
ccmeEphoneTotRegistered = _CcmeEphoneTotRegistered_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 2, 3),
    _CcmeEphoneTotRegistered_Type()
)
ccmeEphoneTotRegistered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneTotRegistered.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneTotRegistered.setDescription("Indicates the total number of Cisco IP phones currently registered to this device.")
_CcmeEphoneTotKeyPhConfigured_Type = Gauge32
_CcmeEphoneTotKeyPhConfigured_Object = MibScalar
ccmeEphoneTotKeyPhConfigured = _CcmeEphoneTotKeyPhConfigured_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 2, 4),
    _CcmeEphoneTotKeyPhConfigured_Type()
)
ccmeEphoneTotKeyPhConfigured.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneTotKeyPhConfigured.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneTotKeyPhConfigured.setDescription("Indicates the total number of configured Cisco IP phones that are marked as Key phones on this device.")
_CcmeEphoneTotKeyPhRegistered_Type = Gauge32
_CcmeEphoneTotKeyPhRegistered_Object = MibScalar
ccmeEphoneTotKeyPhRegistered = _CcmeEphoneTotKeyPhRegistered_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 2, 5),
    _CcmeEphoneTotKeyPhRegistered_Type()
)
ccmeEphoneTotKeyPhRegistered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneTotKeyPhRegistered.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneTotKeyPhRegistered.setDescription("Indicates the total number of Key Cisco IP phones currently registered to this device.")
_CcmeEphoneActTable_Object = MibTable
ccmeEphoneActTable = _CcmeEphoneActTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 2, 6)
)
if mibBuilder.loadTexts:
    ccmeEphoneActTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneActTable.setDescription("A list of all IP phones currently registered on this device.")
_CcmeEphoneActEntry_Object = MibTableRow
ccmeEphoneActEntry = _CcmeEphoneActEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 2, 6, 1)
)
ccmeEphoneActEntry.setIndexNames(
    (0, "CISCO-CCME-MIB", "ccmeEphoneTag"),
)
if mibBuilder.loadTexts:
    ccmeEphoneActEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneActEntry.setDescription("Information about an IP phone seen by this device. There is an entry added for each new IP phone registration in this table. Entry is removed once the phone is deceased or re-registered.")
_CcmeEphoneDeviceName_Type = SnmpAdminString
_CcmeEphoneDeviceName_Object = MibTableColumn
ccmeEphoneDeviceName = _CcmeEphoneDeviceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 2, 6, 1, 1),
    _CcmeEphoneDeviceName_Type()
)
ccmeEphoneDeviceName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneDeviceName.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDeviceName.setDescription("Type and model of Cisco IP phone as seen in the registration on this device.")


class _CcmeEphoneRegState_Type(Integer32):
    """Custom type ccmeEphoneRegState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("registered", 1),
          ("unregistered", 2),
          ("deceased", 3))
    )


_CcmeEphoneRegState_Type.__name__ = "Integer32"
_CcmeEphoneRegState_Object = MibTableColumn
ccmeEphoneRegState = _CcmeEphoneRegState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 2, 6, 1, 2),
    _CcmeEphoneRegState_Type()
)
ccmeEphoneRegState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneRegState.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneRegState.setDescription("The registration state of the Cisco IP phone. registered(1) - indicates the phone is active. unregistered(2) - indicates the connection to Cisco IP phone was closed in normal manner. deceased(3) - indicates the connection to the Cisco IP phone was closed because of a keep-alive timeout.")


class _CcmeEphoneActiveDN_Type(Integer32):
    """Custom type ccmeEphoneActiveDN based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 20),
    )


_CcmeEphoneActiveDN_Type.__name__ = "Integer32"
_CcmeEphoneActiveDN_Object = MibTableColumn
ccmeEphoneActiveDN = _CcmeEphoneActiveDN_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 2, 6, 1, 3),
    _CcmeEphoneActiveDN_Type()
)
ccmeEphoneActiveDN.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneActiveDN.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneActiveDN.setDescription("Current active DN (line) on the IP phone.")


class _CcmeEphoneActivityStatus_Type(Integer32):
    """Custom type ccmeEphoneActivityStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("onhook", 1),
          ("offhook", 2),
          ("ringing", 3),
          ("paging", 4))
    )


_CcmeEphoneActivityStatus_Type.__name__ = "Integer32"
_CcmeEphoneActivityStatus_Object = MibTableColumn
ccmeEphoneActivityStatus = _CcmeEphoneActivityStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 2, 6, 1, 4),
    _CcmeEphoneActivityStatus_Type()
)
ccmeEphoneActivityStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneActivityStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneActivityStatus.setDescription("Current status of the Cisco IP phone as seen on this device. onhook(1) - Phone is on-hook. offhook(2) - Phone is off-hook. ringing(3) - Phone is ringing. paging(4) - Phone is receiving an audio page.")
_CcmeEphoneKeepAliveCnt_Type = Counter32
_CcmeEphoneKeepAliveCnt_Object = MibTableColumn
ccmeEphoneKeepAliveCnt = _CcmeEphoneKeepAliveCnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 2, 6, 1, 5),
    _CcmeEphoneKeepAliveCnt_Type()
)
ccmeEphoneKeepAliveCnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneKeepAliveCnt.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneKeepAliveCnt.setDescription("Number of keepalive messages received from the Cisco IP phone by this device since the phone registered.")
_CcmeEphonePendingReset_Type = TruthValue
_CcmeEphonePendingReset_Object = MibTableColumn
ccmeEphonePendingReset = _CcmeEphonePendingReset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 2, 6, 1, 6),
    _CcmeEphonePendingReset_Type()
)
ccmeEphonePendingReset.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphonePendingReset.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphonePendingReset.setDescription("Pending reset operation on this IP phone as seen by this device. True indicating reset is pending.")
_CcmeEphoneRegTime_Type = SnmpAdminString
_CcmeEphoneRegTime_Object = MibTableColumn
ccmeEphoneRegTime = _CcmeEphoneRegTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 2, 6, 1, 7),
    _CcmeEphoneRegTime_Type()
)
ccmeEphoneRegTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneRegTime.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneRegTime.setDescription("Time this phone registered to this device.")
_CcmeEphoneCurrentFirmwareRev_Type = SnmpAdminString
_CcmeEphoneCurrentFirmwareRev_Object = MibTableColumn
ccmeEphoneCurrentFirmwareRev = _CcmeEphoneCurrentFirmwareRev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 2, 6, 1, 8),
    _CcmeEphoneCurrentFirmwareRev_Type()
)
ccmeEphoneCurrentFirmwareRev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneCurrentFirmwareRev.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneCurrentFirmwareRev.setDescription("The current vendor-specific firmware version string provided by the Cisco IP phone during registration on this device.")
_CcmeEphonePreviousFirmwareRev_Type = SnmpAdminString
_CcmeEphonePreviousFirmwareRev_Object = MibTableColumn
ccmeEphonePreviousFirmwareRev = _CcmeEphonePreviousFirmwareRev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 2, 6, 1, 9),
    _CcmeEphonePreviousFirmwareRev_Type()
)
ccmeEphonePreviousFirmwareRev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphonePreviousFirmwareRev.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphonePreviousFirmwareRev.setDescription("The previous vendor-specific firmware version of Cisco IP phone provided by the Cisco IP phone during registration on this device.")
_CcmeEphoneLastError_Type = SnmpAdminString
_CcmeEphoneLastError_Object = MibTableColumn
ccmeEphoneLastError = _CcmeEphoneLastError_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 2, 6, 1, 10),
    _CcmeEphoneLastError_Type()
)
ccmeEphoneLastError.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneLastError.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneLastError.setDescription("Reason for last reset of the phone as seen by this device. Reason for last reset of phone could be 'TCP-timeout' or 'CallManager-closed-TCP' or 'Initialized'.")
_CcmeEphoneObservedType_Type = SnmpAdminString
_CcmeEphoneObservedType_Object = MibTableColumn
ccmeEphoneObservedType = _CcmeEphoneObservedType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 2, 6, 1, 11),
    _CcmeEphoneObservedType_Type()
)
ccmeEphoneObservedType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneObservedType.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneObservedType.setDescription("Type and model of Cisco IP phone received by this device during the registration of IP phone.")
_CcmeEphoneLoginStatus_Type = TruthValue
_CcmeEphoneLoginStatus_Object = MibTableColumn
ccmeEphoneLoginStatus = _CcmeEphoneLoginStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 2, 6, 1, 12),
    _CcmeEphoneLoginStatus_Type()
)
ccmeEphoneLoginStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneLoginStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneLoginStatus.setDescription("True indicates that a phone user is currently logged in on this phone. False indicates no phone user currently logged in on this phone.")
_CcmeEphoneDnDStatus_Type = TruthValue
_CcmeEphoneDnDStatus_Object = MibTableColumn
ccmeEphoneDnDStatus = _CcmeEphoneDnDStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 2, 6, 1, 13),
    _CcmeEphoneDnDStatus_Type()
)
ccmeEphoneDnDStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneDnDStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnDStatus.setDescription("True indicates that phone is set do-not-disturb (DnD) on one or more of the phone's extensions used by the Cisco IP phone. False indicates no DnD is set.")
_CcmeEphoneDebugStatus_Type = TruthValue
_CcmeEphoneDebugStatus_Object = MibTableColumn
ccmeEphoneDebugStatus = _CcmeEphoneDebugStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 2, 6, 1, 14),
    _CcmeEphoneDebugStatus_Type()
)
ccmeEphoneDebugStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneDebugStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDebugStatus.setDescription("True indicates that phone is set in debug mode. False indicates no debug is disabled on this IP phone.")
_CcmeEphoneMediaActive_Type = TruthValue
_CcmeEphoneMediaActive_Object = MibTableColumn
ccmeEphoneMediaActive = _CcmeEphoneMediaActive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 2, 6, 1, 15),
    _CcmeEphoneMediaActive_Type()
)
ccmeEphoneMediaActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneMediaActive.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneMediaActive.setDescription("True indicates that phone is in active conversation. False indicates no conversation is ongoing.")
_CcmeEphoneTAPIClient_Type = TruthValue
_CcmeEphoneTAPIClient_Object = MibTableColumn
ccmeEphoneTAPIClient = _CcmeEphoneTAPIClient_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 2, 6, 1, 16),
    _CcmeEphoneTAPIClient_Type()
)
ccmeEphoneTAPIClient.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneTAPIClient.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneTAPIClient.setDescription("True indicates that phone is a TAPI client. False indicates the phone is not TAPI client.")


class _CcmeEphoneMediaCapability_Type(Integer32):
    """Custom type ccmeEphoneMediaCapability based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("audioOnly", 1),
          ("audioVideo", 2))
    )


_CcmeEphoneMediaCapability_Type.__name__ = "Integer32"
_CcmeEphoneMediaCapability_Object = MibTableColumn
ccmeEphoneMediaCapability = _CcmeEphoneMediaCapability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 2, 6, 1, 17),
    _CcmeEphoneMediaCapability_Type()
)
ccmeEphoneMediaCapability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneMediaCapability.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneMediaCapability.setDescription("Indicates whether the registered IP phone is capable of supporting audio or video. audioOnly(1) - IP phone is only audio capable. audioVideo(2) - IP phone is audio and video capable.")
_CcmeEphoneRemote_Type = TruthValue
_CcmeEphoneRemote_Object = MibTableColumn
ccmeEphoneRemote = _CcmeEphoneRemote_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 2, 6, 1, 18),
    _CcmeEphoneRemote_Type()
)
ccmeEphoneRemote.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneRemote.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneRemote.setDescription("True indicates that phone is suspected not to be on the local area network(LAN). This is derived from the ARP entry not seen on this device. False indicates the phone is in the same LAN as device.")


class _CcmeMohSource_Type(Integer32):
    """Custom type ccmeMohSource based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("flash", 1),
          ("liveFeed", 2))
    )


_CcmeMohSource_Type.__name__ = "Integer32"
_CcmeMohSource_Object = MibScalar
ccmeMohSource = _CcmeMohSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 2, 7),
    _CcmeMohSource_Type()
)
ccmeMohSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeMohSource.setStatus("current")
if mibBuilder.loadTexts:
    ccmeMohSource.setDescription("Cisco CallManager Express system can derive music-on-hold (MOH) from two locations. If flash (1) is displayed, the router is currently picking MOH stream from an audio file configured in flash file system. The location of the file is provided by ccmeMohFlashFile object. If liveFeed (2) is displayed, the router is currently picking MOH stream from an incoming call audio stream. Normally, a single ephone-dn would be configured to accept liveFeed call. ccmeEphoneDnType with moh type will specify this DN.")
_CcmeNightServiceEnabled_Type = TruthValue
_CcmeNightServiceEnabled_Object = MibScalar
ccmeNightServiceEnabled = _CcmeNightServiceEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 2, 8),
    _CcmeNightServiceEnabled_Type()
)
ccmeNightServiceEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeNightServiceEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ccmeNightServiceEnabled.setDescription("Indicates the current Night service state. 'true' means that Night service is active. 'false' means that Night service is inactive.")
_CcmeEMphoneTot_Type = Counter32
_CcmeEMphoneTot_Object = MibScalar
ccmeEMphoneTot = _CcmeEMphoneTot_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 2, 9),
    _CcmeEMphoneTot_Type()
)
ccmeEMphoneTot.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEMphoneTot.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEMphoneTot.setDescription("Indicates the total number of Cisco IP Extension Mobility phones (EMphones) seen by this device since the last reset.")
_CcmeEMphoneTotRegistered_Type = Gauge32
_CcmeEMphoneTotRegistered_Object = MibScalar
ccmeEMphoneTotRegistered = _CcmeEMphoneTotRegistered_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 2, 10),
    _CcmeEMphoneTotRegistered_Type()
)
ccmeEMphoneTotRegistered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEMphoneTotRegistered.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEMphoneTotRegistered.setDescription("This object indicates the total number of Cisco IP Extension Mobility phones registered to this CCME.")
_CcmeHistoryStats_ObjectIdentity = ObjectIdentity
ccmeHistoryStats = _CcmeHistoryStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 3)
)
_CcmeEphoneDnChStatsHistoryTable_Object = MibTable
ccmeEphoneDnChStatsHistoryTable = _CcmeEphoneDnChStatsHistoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 3, 1)
)
if mibBuilder.loadTexts:
    ccmeEphoneDnChStatsHistoryTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnChStatsHistoryTable.setDescription("A list of statistics for all Ephone-DN's (lines) on this device.")
_CcmeEphoneDnChStatsHistoryEntry_Object = MibTableRow
ccmeEphoneDnChStatsHistoryEntry = _CcmeEphoneDnChStatsHistoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 3, 1, 1)
)
ccmeEphoneDnChStatsHistoryEntry.setIndexNames(
    (0, "CISCO-CCME-MIB", "ccmeEphoneDnTag"),
    (0, "CISCO-CCME-MIB", "ccmeEphoneDnChNum"),
)
if mibBuilder.loadTexts:
    ccmeEphoneDnChStatsHistoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnChStatsHistoryEntry.setDescription("Statistical information about an Ephone-DN. There is an entry added for each new Ephone-DN configured in this table. Entry is removed once the Ephone-DN is removed from this device configuration.")


class _CcmeEphoneDnChNum_Type(Integer32):
    """Custom type ccmeEphoneDnChNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2),
    )


_CcmeEphoneDnChNum_Type.__name__ = "Integer32"
_CcmeEphoneDnChNum_Object = MibTableColumn
ccmeEphoneDnChNum = _CcmeEphoneDnChNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 3, 1, 1, 1),
    _CcmeEphoneDnChNum_Type()
)
ccmeEphoneDnChNum.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmeEphoneDnChNum.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnChNum.setDescription("The Ephone-DN (line) channel number for this entry.")
_CcmeEphoneDnChIncoming_Type = Counter32
_CcmeEphoneDnChIncoming_Object = MibTableColumn
ccmeEphoneDnChIncoming = _CcmeEphoneDnChIncoming_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 3, 1, 1, 2),
    _CcmeEphoneDnChIncoming_Type()
)
ccmeEphoneDnChIncoming.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneDnChIncoming.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnChIncoming.setDescription("Total number of incoming calls received by this Ephone-DN (line) channel.")
_CcmeEphoneDnChInAnswered_Type = Counter32
_CcmeEphoneDnChInAnswered_Object = MibTableColumn
ccmeEphoneDnChInAnswered = _CcmeEphoneDnChInAnswered_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 3, 1, 1, 3),
    _CcmeEphoneDnChInAnswered_Type()
)
ccmeEphoneDnChInAnswered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneDnChInAnswered.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnChInAnswered.setDescription("Total number of incoming calls answered by this Ephone-DN (line) channel.")
_CcmeEphoneDnChOutbound_Type = Counter32
_CcmeEphoneDnChOutbound_Object = MibTableColumn
ccmeEphoneDnChOutbound = _CcmeEphoneDnChOutbound_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 3, 1, 1, 4),
    _CcmeEphoneDnChOutbound_Type()
)
ccmeEphoneDnChOutbound.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneDnChOutbound.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnChOutbound.setDescription("Total number of calls placed by this Ephone-DN (line) channel.")
_CcmeEphoneDnChOutAnswered_Type = Counter32
_CcmeEphoneDnChOutAnswered_Object = MibTableColumn
ccmeEphoneDnChOutAnswered = _CcmeEphoneDnChOutAnswered_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 3, 1, 1, 5),
    _CcmeEphoneDnChOutAnswered_Type()
)
ccmeEphoneDnChOutAnswered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneDnChOutAnswered.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnChOutAnswered.setDescription("Total number of calls that were placed and answered by this Ephone-DN (line) channel.")
_CcmeEphoneDnChOutBusy_Type = Counter32
_CcmeEphoneDnChOutBusy_Object = MibTableColumn
ccmeEphoneDnChOutBusy = _CcmeEphoneDnChOutBusy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 3, 1, 1, 6),
    _CcmeEphoneDnChOutBusy_Type()
)
ccmeEphoneDnChOutBusy.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneDnChOutBusy.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnChOutBusy.setDescription("Total number of calls that were placed from this channel and were not answered because of busy line.")
_CcmeEphoneDnChDiscAtConn_Type = Counter32
_CcmeEphoneDnChDiscAtConn_Object = MibTableColumn
ccmeEphoneDnChDiscAtConn = _CcmeEphoneDnChDiscAtConn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 3, 1, 1, 7),
    _CcmeEphoneDnChDiscAtConn_Type()
)
ccmeEphoneDnChDiscAtConn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneDnChDiscAtConn.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnChDiscAtConn.setDescription("Total number of calls that were placed from this channel and were disconnected during call setup.")
_CcmeEphoneDnChDiscAtAlert_Type = Counter32
_CcmeEphoneDnChDiscAtAlert_Object = MibTableColumn
ccmeEphoneDnChDiscAtAlert = _CcmeEphoneDnChDiscAtAlert_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 3, 1, 1, 8),
    _CcmeEphoneDnChDiscAtAlert_Type()
)
ccmeEphoneDnChDiscAtAlert.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneDnChDiscAtAlert.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnChDiscAtAlert.setDescription("Total number of calls that were placed from this channel and were disconnected during call alerting stage.")
_CcmeEphoneDnChDiscAtHold_Type = Counter32
_CcmeEphoneDnChDiscAtHold_Object = MibTableColumn
ccmeEphoneDnChDiscAtHold = _CcmeEphoneDnChDiscAtHold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 3, 1, 1, 9),
    _CcmeEphoneDnChDiscAtHold_Type()
)
ccmeEphoneDnChDiscAtHold.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneDnChDiscAtHold.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnChDiscAtHold.setDescription("Total number of calls that were placed from this channel and were disconnected during call was put on hold.")
_CcmeEphoneDnChDiscAtRing_Type = Counter32
_CcmeEphoneDnChDiscAtRing_Object = MibTableColumn
ccmeEphoneDnChDiscAtRing = _CcmeEphoneDnChDiscAtRing_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 3, 1, 1, 10),
    _CcmeEphoneDnChDiscAtRing_Type()
)
ccmeEphoneDnChDiscAtRing.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneDnChDiscAtRing.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnChDiscAtRing.setDescription("Total number of calls that were received on this channel and were disconnected during alerting state.")
_CcmeEphoneDnChDiscCauseNearEnd_Type = Integer32
_CcmeEphoneDnChDiscCauseNearEnd_Object = MibTableColumn
ccmeEphoneDnChDiscCauseNearEnd = _CcmeEphoneDnChDiscCauseNearEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 3, 1, 1, 11),
    _CcmeEphoneDnChDiscCauseNearEnd_Type()
)
ccmeEphoneDnChDiscCauseNearEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneDnChDiscCauseNearEnd.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnChDiscCauseNearEnd.setDescription("The last near end disconnect cause code seen by this channel.")
_CcmeEphoneDnChDiscCauseFarEnd_Type = Integer32
_CcmeEphoneDnChDiscCauseFarEnd_Object = MibTableColumn
ccmeEphoneDnChDiscCauseFarEnd = _CcmeEphoneDnChDiscCauseFarEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 1, 3, 1, 1, 12),
    _CcmeEphoneDnChDiscCauseFarEnd_Type()
)
ccmeEphoneDnChDiscCauseFarEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmeEphoneDnChDiscCauseFarEnd.setStatus("current")
if mibBuilder.loadTexts:
    ccmeEphoneDnChDiscCauseFarEnd.setDescription("The last far end disconnect cause code seen by this channel.")
_CiscoCcmeMIBConform_ObjectIdentity = ObjectIdentity
ciscoCcmeMIBConform = _CiscoCcmeMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 2)
)
_CiscoCcmeMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoCcmeMIBCompliances = _CiscoCcmeMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 2, 1)
)
_CiscoCcmeMIBGroups_ObjectIdentity = ObjectIdentity
ciscoCcmeMIBGroups = _CiscoCcmeMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 2, 2)
)

# Managed Objects groups

ccmeConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 2, 2, 1)
)
ccmeConfigGroup.setObjects(
      *(("CISCO-CCME-MIB", "ccmeEnabled"),
        ("CISCO-CCME-MIB", "ccmeVersion"),
        ("CISCO-CCME-MIB", "ccmeIPAddressType"),
        ("CISCO-CCME-MIB", "ccmeIPAddress"),
        ("CISCO-CCME-MIB", "ccmePortNumber"),
        ("CISCO-CCME-MIB", "ccmeMaxEphones"),
        ("CISCO-CCME-MIB", "ccmeMaxDirectoryNumber"),
        ("CISCO-CCME-MIB", "ccmeMaxConferences"),
        ("CISCO-CCME-MIB", "ccmeMaxRedirect"),
        ("CISCO-CCME-MIB", "ccmeScriptName"),
        ("CISCO-CCME-MIB", "ccmeVoiceMailNumber"),
        ("CISCO-CCME-MIB", "ccmeMwiRelay"),
        ("CISCO-CCME-MIB", "ccmeMwiExpires"),
        ("CISCO-CCME-MIB", "ccmeTransferSystem"),
        ("CISCO-CCME-MIB", "ccmeTimeFormat"),
        ("CISCO-CCME-MIB", "ccmeDateFormat"),
        ("CISCO-CCME-MIB", "ccmeUrlforServicesBtn"),
        ("CISCO-CCME-MIB", "ccmeUrlforDirectoriesBtn"),
        ("CISCO-CCME-MIB", "ccmeMohFlashFile"),
        ("CISCO-CCME-MIB", "ccmeMohMulticastFromFlashEnabled"),
        ("CISCO-CCME-MIB", "ccmeMohFlashMulticastIPAddrType"),
        ("CISCO-CCME-MIB", "ccmeMohFlashMulticastIPAddr"),
        ("CISCO-CCME-MIB", "ccmeMohFlashMulticastPortNum"),
        ("CISCO-CCME-MIB", "ccmePhoneType"),
        ("CISCO-CCME-MIB", "ccmePhoneFirmwareRev"),
        ("CISCO-CCME-MIB", "ccmeTransferPattern"),
        ("CISCO-CCME-MIB", "ccmeTransferPatternType"),
        ("CISCO-CCME-MIB", "ccmeWebGUIEditEnabled"),
        ("CISCO-CCME-MIB", "ccmeWebGUITimeEnabled"),
        ("CISCO-CCME-MIB", "ccmeAfterHrsBlockPattern"),
        ("CISCO-CCME-MIB", "ccmeAfterHrsBlockPatternAllTime"),
        ("CISCO-CCME-MIB", "ccmeAfterHrsBlockDateMonth"),
        ("CISCO-CCME-MIB", "ccmeAfterHrsBlockDate"),
        ("CISCO-CCME-MIB", "ccmeAfterHrsBlockDateStartHour"),
        ("CISCO-CCME-MIB", "ccmeAfterHrsBlockDateStartMin"),
        ("CISCO-CCME-MIB", "ccmeAfterHrsBlockDateStopHour"),
        ("CISCO-CCME-MIB", "ccmeAfterHrsBlockDateStopMin"),
        ("CISCO-CCME-MIB", "ccmeAfterHrsBlockDay"),
        ("CISCO-CCME-MIB", "ccmeAfterHrsBlockDayStartHour"),
        ("CISCO-CCME-MIB", "ccmeAfterHrsBlockDayStartMin"),
        ("CISCO-CCME-MIB", "ccmeAfterHrsBlockDayStopHour"),
        ("CISCO-CCME-MIB", "ccmeAfterHrsBlockDayStopMin"),
        ("CISCO-CCME-MIB", "ccmeNightServiceCode"),
        ("CISCO-CCME-MIB", "ccmeNightServiceDateMonth"),
        ("CISCO-CCME-MIB", "ccmeNightServiceDate"),
        ("CISCO-CCME-MIB", "ccmeNightServiceDateStartHour"),
        ("CISCO-CCME-MIB", "ccmeNightServiceDateStartMin"),
        ("CISCO-CCME-MIB", "ccmeNightServiceDateStopHour"),
        ("CISCO-CCME-MIB", "ccmeNightServiceDateStopMin"),
        ("CISCO-CCME-MIB", "ccmeNightServiceDay"),
        ("CISCO-CCME-MIB", "ccmeNightServiceDayStartHour"),
        ("CISCO-CCME-MIB", "ccmeNightServiceDayStartMin"),
        ("CISCO-CCME-MIB", "ccmeNightServiceDayStopHour"),
        ("CISCO-CCME-MIB", "ccmeNightServiceDayStopMin"),
        ("CISCO-CCME-MIB", "ccmeFXOHookFlashEnabled"),
        ("CISCO-CCME-MIB", "ccmeSecondaryDialTonePrefix"),
        ("CISCO-CCME-MIB", "ccmeWebAdminSystemUser"),
        ("CISCO-CCME-MIB", "ccmeWebAdminCustomerUser"),
        ("CISCO-CCME-MIB", "ccmeSystemMessage"),
        ("CISCO-CCME-MIB", "ccmeDialplanPatternTag"),
        ("CISCO-CCME-MIB", "ccmeDialplanPattern"),
        ("CISCO-CCME-MIB", "ccmeDialplanExtLength"),
        ("CISCO-CCME-MIB", "ccmeDialplanExtPattern"),
        ("CISCO-CCME-MIB", "ccmeDialplanAllowRegiEnabled"),
        ("CISCO-CCME-MIB", "ccmeKeepAliveTimeout"),
        ("CISCO-CCME-MIB", "ccmeInterDigitTimeout"),
        ("CISCO-CCME-MIB", "ccmeBusyTimeout"),
        ("CISCO-CCME-MIB", "ccmeAlertTimeout"),
        ("CISCO-CCME-MIB", "ccmeEphoneIpAddressType"),
        ("CISCO-CCME-MIB", "ccmeEphoneIpAddress"),
        ("CISCO-CCME-MIB", "ccmeEphoneMacAddress"),
        ("CISCO-CCME-MIB", "ccmeEphoneModel"),
        ("CISCO-CCME-MIB", "ccmeEphoneDnType"),
        ("CISCO-CCME-MIB", "ccmeEphoneDnMode"),
        ("CISCO-CCME-MIB", "ccmeEphoneDnPriNum"),
        ("CISCO-CCME-MIB", "ccmeEphoneDnSecNum"),
        ("CISCO-CCME-MIB", "ccmeEphoneDnName"),
        ("CISCO-CCME-MIB", "ccmeEphoneDnLabel"),
        ("CISCO-CCME-MIB", "ccmeEphoneDnPriPref"),
        ("CISCO-CCME-MIB", "ccmeEphoneDnSecPref"),
        ("CISCO-CCME-MIB", "ccmeEphoneDnCFBusyNum"),
        ("CISCO-CCME-MIB", "ccmeEphoneDnCFAllNum"),
        ("CISCO-CCME-MIB", "ccmeEphoneDnCFNoAnNum"),
        ("CISCO-CCME-MIB", "ccmeEphoneDnCFNoAnTo"),
        ("CISCO-CCME-MIB", "ccmeEphoneDnMwiCapability"),
        ("CISCO-CCME-MIB", "ccmeEphoneDnHuntstop"),
        ("CISCO-CCME-MIB", "ccmeEphoneDnHuntstopCh"),
        ("CISCO-CCME-MIB", "ccmeEphoneDnHoldAltTo"),
        ("CISCO-CCME-MIB", "ccmeEphoneDnHoldAltType"),
        ("CISCO-CCME-MIB", "ccmeEphoneDnMwiSipSubscrEnabled"),
        ("CISCO-CCME-MIB", "ccmeEphoneDnScriptName"),
        ("CISCO-CCME-MIB", "ccmeEphoneUsername"),
        ("CISCO-CCME-MIB", "ccmeNotificationEnable"),
        ("CISCO-CCME-MIB", "ccmeSysTrapSeverity"),
        ("CISCO-CCME-MIB", "ccmeSysNotificationReason"),
        ("CISCO-CCME-MIB", "ccmeEphoneUnRegThreshold"),
        ("CISCO-CCME-MIB", "ccmeEphoneKeyPhone"),
        ("CISCO-CCME-MIB", "ccmeEphoneKeepAlive"),
        ("CISCO-CCME-MIB", "ccmeEphoneAutoLineInEnabled"),
        ("CISCO-CCME-MIB", "ccmeEphoneAutoLineOut"),
        ("CISCO-CCME-MIB", "ccmeEphonePagingDn"),
        ("CISCO-CCME-MIB", "ccmeEphonePagingPolicy"),
        ("CISCO-CCME-MIB", "ccmeEphoneTemplate"),
        ("CISCO-CCME-MIB", "ccmeEphoneAftHrsBlkExmptEnabled"),
        ("CISCO-CCME-MIB", "ccmeEphoneNightBellSvcEnabled"),
        ("CISCO-CCME-MIB", "ccmeEphoneAddon"),
        ("CISCO-CCME-MIB", "ccmeEphoneKeepConfEnabled"),
        ("CISCO-CCME-MIB", "ccmeEphoneTrapReason"),
        ("CISCO-CCME-MIB", "ccmeUserAutoLogoutTo"),
        ("CISCO-CCME-MIB", "ccmeUserLoginDeactivateTime"),
        ("CISCO-CCME-MIB", "ccmeMwiSipServerIpAddress"),
        ("CISCO-CCME-MIB", "ccmeMwiSipServerTransportType"),
        ("CISCO-CCME-MIB", "ccmeMwiSipServerPortNumber"),
        ("CISCO-CCME-MIB", "ccmeMwiSipServerRegE164Enabled"),
        ("CISCO-CCME-MIB", "ccmeMwiSipSvrUnsolicitedEnabled"),
        ("CISCO-CCME-MIB", "ccmeCorTag"),
        ("CISCO-CCME-MIB", "ccmeCorListName"),
        ("CISCO-CCME-MIB", "ccmeCorScope"),
        ("CISCO-CCME-MIB", "ccmeCorDirection"),
        ("CISCO-CCME-MIB", "ccmeCorStartingNumber"),
        ("CISCO-CCME-MIB", "ccmeCorEndingNumber"),
        ("CISCO-CCME-MIB", "ccmeCorVoiceRegPoolNumber"),
        ("CISCO-CCME-MIB", "ccmeCorListDefaultEnabled"),
        ("CISCO-CCME-MIB", "ccmeLoopbackDnforward"),
        ("CISCO-CCME-MIB", "ccmeLoopbackDnStrip"),
        ("CISCO-CCME-MIB", "ccmeLoopbackDnPrefix"),
        ("CISCO-CCME-MIB", "ccmeLoopbackDnSuffix"),
        ("CISCO-CCME-MIB", "ccmeLoopbackDnRetryTo"),
        ("CISCO-CCME-MIB", "ccmeLoopbackDnAutoCon"),
        ("CISCO-CCME-MIB", "ccmeLoopbackDnCodec"),
        ("CISCO-CCME-MIB", "ccmeIntercomDnExtensionNum"),
        ("CISCO-CCME-MIB", "ccmeIntercomDnBargeInEnabled"),
        ("CISCO-CCME-MIB", "ccmeIntercomDnAutoAnsEnabled"),
        ("CISCO-CCME-MIB", "ccmeIntercomDnLabel"),
        ("CISCO-CCME-MIB", "ccmeEphoneSpeedDialTag"),
        ("CISCO-CCME-MIB", "ccmeEphoneSpeedDialNumber"),
        ("CISCO-CCME-MIB", "ccmeEphoneSpeedDialLabel"),
        ("CISCO-CCME-MIB", "ccmeEphoneFastDialNumber"),
        ("CISCO-CCME-MIB", "ccmeEphoneFastDialName"),
        ("CISCO-CCME-MIB", "ccmeEphoneOverlayDN"),
        ("CISCO-CCME-MIB", "ccmeMohMulticastIpAddressType"),
        ("CISCO-CCME-MIB", "ccmeMohMulticastIpAddress"),
        ("CISCO-CCME-MIB", "ccmeMohMulticastPortNumber"),
        ("CISCO-CCME-MIB", "ccmeMohMulticastRoute"))
)
if mibBuilder.loadTexts:
    ccmeConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmeConfigGroup.setDescription("A collection of objects which are used to show the configuration of Cisco CallManager Express feature.")

ccmeActiveStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 2, 2, 2)
)
ccmeActiveStatsGroup.setObjects(
      *(("CISCO-CCME-MIB", "ccmeEphoneCallLegs"),
        ("CISCO-CCME-MIB", "ccmeEphoneTot"),
        ("CISCO-CCME-MIB", "ccmeEphoneTotRegistered"),
        ("CISCO-CCME-MIB", "ccmeEphoneTotKeyPhConfigured"),
        ("CISCO-CCME-MIB", "ccmeEphoneTotKeyPhRegistered"),
        ("CISCO-CCME-MIB", "ccmeEphoneDeviceName"),
        ("CISCO-CCME-MIB", "ccmeEphoneRegState"),
        ("CISCO-CCME-MIB", "ccmeEphoneActiveDN"),
        ("CISCO-CCME-MIB", "ccmeEphoneActivityStatus"),
        ("CISCO-CCME-MIB", "ccmeEphoneKeepAliveCnt"),
        ("CISCO-CCME-MIB", "ccmeEphonePendingReset"),
        ("CISCO-CCME-MIB", "ccmeEphoneRegTime"),
        ("CISCO-CCME-MIB", "ccmeEphoneCurrentFirmwareRev"),
        ("CISCO-CCME-MIB", "ccmeEphonePreviousFirmwareRev"),
        ("CISCO-CCME-MIB", "ccmeEphoneLastError"),
        ("CISCO-CCME-MIB", "ccmeEphoneObservedType"),
        ("CISCO-CCME-MIB", "ccmeEphoneLoginStatus"),
        ("CISCO-CCME-MIB", "ccmeEphoneDnDStatus"),
        ("CISCO-CCME-MIB", "ccmeEphoneDebugStatus"),
        ("CISCO-CCME-MIB", "ccmeEphoneMediaActive"),
        ("CISCO-CCME-MIB", "ccmeEphoneTAPIClient"),
        ("CISCO-CCME-MIB", "ccmeEphoneMediaCapability"),
        ("CISCO-CCME-MIB", "ccmeEphoneRemote"),
        ("CISCO-CCME-MIB", "ccmeMohSource"),
        ("CISCO-CCME-MIB", "ccmeNightServiceEnabled"))
)
if mibBuilder.loadTexts:
    ccmeActiveStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmeActiveStatsGroup.setDescription("A collection of objects that show the active status of Cisco CallManager Express, Ephone and EphoneDN.")

ccmeHistoryStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 2, 2, 3)
)
ccmeHistoryStatsGroup.setObjects(
      *(("CISCO-CCME-MIB", "ccmeEphoneDnChIncoming"),
        ("CISCO-CCME-MIB", "ccmeEphoneDnChInAnswered"),
        ("CISCO-CCME-MIB", "ccmeEphoneDnChOutbound"),
        ("CISCO-CCME-MIB", "ccmeEphoneDnChOutAnswered"),
        ("CISCO-CCME-MIB", "ccmeEphoneDnChOutBusy"),
        ("CISCO-CCME-MIB", "ccmeEphoneDnChDiscAtConn"),
        ("CISCO-CCME-MIB", "ccmeEphoneDnChDiscAtAlert"),
        ("CISCO-CCME-MIB", "ccmeEphoneDnChDiscAtHold"),
        ("CISCO-CCME-MIB", "ccmeEphoneDnChDiscAtRing"),
        ("CISCO-CCME-MIB", "ccmeEphoneDnChDiscCauseNearEnd"),
        ("CISCO-CCME-MIB", "ccmeEphoneDnChDiscCauseFarEnd"))
)
if mibBuilder.loadTexts:
    ccmeHistoryStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmeHistoryStatsGroup.setDescription("Selects the group of objects that display the history status of EphoneDN.")

ccmeConfigGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 2, 2, 5)
)
ccmeConfigGroup1.setObjects(
    ("CISCO-CCME-MIB", "ccmeEphonePrimaryDn")
)
if mibBuilder.loadTexts:
    ccmeConfigGroup1.setStatus("current")
if mibBuilder.loadTexts:
    ccmeConfigGroup1.setDescription("A collection of object which indicates the primary extension DN of an IP phone.")

ccmeConfigGroupEM = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 2, 2, 6)
)
ccmeConfigGroupEM.setObjects(
      *(("CISCO-CCME-MIB", "ccmeEMUserProfileTag"),
        ("CISCO-CCME-MIB", "ccmeEMLogOutProfileTag"),
        ("CISCO-CCME-MIB", "ccmeEMUserDirNum"),
        ("CISCO-CCME-MIB", "ccmeEMUserDirNumOverlay"),
        ("CISCO-CCME-MIB", "ccmeEMLogoutDirNum"),
        ("CISCO-CCME-MIB", "ccmeEMLogoutDirNumOverlay"))
)
if mibBuilder.loadTexts:
    ccmeConfigGroupEM.setStatus("current")
if mibBuilder.loadTexts:
    ccmeConfigGroupEM.setDescription("A collection of object which indicates a Cisco extension mobility IP phone.")

ccmeActiveStatsGroupEM = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 2, 2, 7)
)
ccmeActiveStatsGroupEM.setObjects(
      *(("CISCO-CCME-MIB", "ccmeEMphoneTot"),
        ("CISCO-CCME-MIB", "ccmeEMphoneTotRegistered"))
)
if mibBuilder.loadTexts:
    ccmeActiveStatsGroupEM.setStatus("current")
if mibBuilder.loadTexts:
    ccmeActiveStatsGroupEM.setDescription("A collection of objects that show the active status of Extension Mobility phones on this Cisco CallManager Express.")


# Notification objects

ccmeStatusChangeNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 0, 0, 1)
)
ccmeStatusChangeNotif.setObjects(
      *(("CISCO-CCME-MIB", "ccmeSysTrapSeverity"),
        ("CISCO-CCME-MIB", "ccmeEnabled"),
        ("CISCO-CCME-MIB", "ccmeSysNotificationReason"))
)
if mibBuilder.loadTexts:
    ccmeStatusChangeNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccmeStatusChangeNotif.setDescription("A ccmeStatusChangeNotif is generated if there is a change in ccmeEnabled. This notification is generated only when value of the 'ccmeNotificationEnable' object is 'true'.")

ccmeEphoneUnRegThresholdExceed = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 0, 0, 2)
)
ccmeEphoneUnRegThresholdExceed.setObjects(
    ("CISCO-CCME-MIB", "ccmeEphoneUnRegThreshold")
)
if mibBuilder.loadTexts:
    ccmeEphoneUnRegThresholdExceed.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccmeEphoneUnRegThresholdExceed.setDescription("This notification is generated every time the total number of Ephones registered is exceeded and then dropped below threshold specified by 'ccmeEphoneUnRegThreshold' object. This objects is generated only if 'ccmeNotificationEnable' object is 'true'.")

ccmeEPhoneDeceased = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 0, 0, 3)
)
ccmeEPhoneDeceased.setObjects(
      *(("CISCO-CCME-MIB", "ccmeEphoneIpAddress"),
        ("CISCO-CCME-MIB", "ccmeEphoneRegState"))
)
if mibBuilder.loadTexts:
    ccmeEPhoneDeceased.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccmeEPhoneDeceased.setDescription("This notification is generated every time registered Ephone changes state to 'Deceased', indicating that the connection to the Cisco IP phone was closed because of a keepalive timeout. This objects is generated only if 'ccmeNotificationEnable' object is 'true'.")

ccmeEPhoneRegFailed = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 0, 0, 4)
)
ccmeEPhoneRegFailed.setObjects(
      *(("CISCO-CCME-MIB", "ccmeEphoneIpAddress"),
        ("CISCO-CCME-MIB", "ccmeEphoneTrapReason"))
)
if mibBuilder.loadTexts:
    ccmeEPhoneRegFailed.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccmeEPhoneRegFailed.setDescription("This notification is generated every time an Ephone attempts to register but fails. This notification is only for those failures seen by the CCME or SRST gateway. This objects is generated only if 'ccmeNotificationEnable' object is 'true'.")

ccmeEphoneLoginFailed = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 0, 0, 5)
)
ccmeEphoneLoginFailed.setObjects(
      *(("CISCO-CCME-MIB", "ccmeEphoneIpAddress"),
        ("CISCO-CCME-MIB", "ccmeEphoneTrapReason"))
)
if mibBuilder.loadTexts:
    ccmeEphoneLoginFailed.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccmeEphoneLoginFailed.setDescription("This notification is generated every time an Ephone user login is rejected/failed. This objects is generated only if 'ccmeNotificationEnable' object is 'true'.")

ccmeNightServiceChangeNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 0, 0, 6)
)
ccmeNightServiceChangeNotif.setObjects(
    ("CISCO-CCME-MIB", "ccmeEphoneTrapReason")
)
if mibBuilder.loadTexts:
    ccmeNightServiceChangeNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccmeNightServiceChangeNotif.setDescription("A ccmeNightServiceChangeNotif notification is generated if there is change in night service status on this device. This objects is generated only if 'ccmeNotificationEnable' object is 'true'.")

ccmeLivefeedMohFailedNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 0, 0, 7)
)
ccmeLivefeedMohFailedNotif.setObjects(
    ("CISCO-CCME-MIB", "ccmeEphoneTrapReason")
)
if mibBuilder.loadTexts:
    ccmeLivefeedMohFailedNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccmeLivefeedMohFailedNotif.setDescription("A ccmeLivefeedMohFailedNotif notification is generated when the Music-on-hold (Moh) live feed has failed. This objects is generated only if 'ccmeNotificationEnable' object is 'true'.")

ccmeMaxConferenceNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 0, 0, 8)
)
ccmeMaxConferenceNotif.setObjects(
    ("CISCO-CCME-MIB", "ccmeEphoneTrapReason")
)
if mibBuilder.loadTexts:
    ccmeMaxConferenceNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccmeMaxConferenceNotif.setDescription("A ccmeMaxConferenceNotif notification is generated if the maximum number of simultaneous three-party conferences supported by the Cisco CallManager Express is exceeded. This objects is generated only if 'ccmeNotificationEnable' object is 'true'.")

ccmeKeyEphoneRegChangeNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 0, 0, 9)
)
ccmeKeyEphoneRegChangeNotif.setObjects(
      *(("CISCO-CCME-MIB", "ccmeEphoneIpAddress"),
        ("CISCO-CCME-MIB", "ccmeEphoneRegState"))
)
if mibBuilder.loadTexts:
    ccmeKeyEphoneRegChangeNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccmeKeyEphoneRegChangeNotif.setDescription("A ccmeKeyEphoneRegChangeNotif notification is generated if there is a change in the registration status of Key IP phone. This objects is generated only if 'ccmeNotificationEnable' object is 'true'.")


# Notifications groups

ccmeNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 2, 2, 4)
)
ccmeNotifGroup.setObjects(
      *(("CISCO-CCME-MIB", "ccmeStatusChangeNotif"),
        ("CISCO-CCME-MIB", "ccmeEphoneUnRegThresholdExceed"),
        ("CISCO-CCME-MIB", "ccmeEPhoneDeceased"),
        ("CISCO-CCME-MIB", "ccmeEPhoneRegFailed"),
        ("CISCO-CCME-MIB", "ccmeEphoneLoginFailed"),
        ("CISCO-CCME-MIB", "ccmeNightServiceChangeNotif"),
        ("CISCO-CCME-MIB", "ccmeLivefeedMohFailedNotif"),
        ("CISCO-CCME-MIB", "ccmeMaxConferenceNotif"),
        ("CISCO-CCME-MIB", "ccmeKeyEphoneRegChangeNotif"))
)
if mibBuilder.loadTexts:
    ccmeNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccmeNotifGroup.setDescription("A collection of notifications for the Cisco CallManager Express features.")


# Agent capabilities


# Module compliance

ciscoCcmeMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 2, 1, 1)
)
ciscoCcmeMIBCompliance.setObjects(
      *(("CISCO-CCME-MIB", "ccmeConfigGroup"),
        ("CISCO-CCME-MIB", "ccmeActiveStatsGroup"),
        ("CISCO-CCME-MIB", "ccmeHistoryStatsGroup"),
        ("CISCO-CCME-MIB", "ccmeNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoCcmeMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoCcmeMIBCompliance.setDescription("The compliance statement for the Cisco CallManager Express MIB.")

ciscoCcmeMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 2, 1, 2)
)
ciscoCcmeMIBComplianceRev1.setObjects(
      *(("CISCO-CCME-MIB", "ccmeActiveStatsGroup"),
        ("CISCO-CCME-MIB", "ccmeHistoryStatsGroup"),
        ("CISCO-CCME-MIB", "ccmeNotifGroup"),
        ("CISCO-CCME-MIB", "ccmeConfigGroup"),
        ("CISCO-CCME-MIB", "ccmeConfigGroup1"))
)
if mibBuilder.loadTexts:
    ciscoCcmeMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoCcmeMIBComplianceRev1.setDescription("The compliance statement for the Cisco CallManager Express MIB.")

ciscoCcmeMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 439, 2, 1, 3)
)
ciscoCcmeMIBComplianceRev2.setObjects(
      *(("CISCO-CCME-MIB", "ccmeConfigGroup"),
        ("CISCO-CCME-MIB", "ccmeActiveStatsGroup"),
        ("CISCO-CCME-MIB", "ccmeHistoryStatsGroup"),
        ("CISCO-CCME-MIB", "ccmeNotifGroup"),
        ("CISCO-CCME-MIB", "ccmeConfigGroup1"),
        ("CISCO-CCME-MIB", "ccmeConfigGroupEM"),
        ("CISCO-CCME-MIB", "ccmeActiveStatsGroupEM"))
)
if mibBuilder.loadTexts:
    ciscoCcmeMIBComplianceRev2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCcmeMIBComplianceRev2.setDescription("Add the enhancement to monitor Extension Mobility phones including their configuration")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CCME-MIB",
    **{"CcmeDigitPatternString": CcmeDigitPatternString,
       "CcmeNightServiceCodeString": CcmeNightServiceCodeString,
       "ciscoCcmeMIB": ciscoCcmeMIB,
       "ciscoCcmeMIBNotifs": ciscoCcmeMIBNotifs,
       "ccmeMIBNotifications": ccmeMIBNotifications,
       "ccmeStatusChangeNotif": ccmeStatusChangeNotif,
       "ccmeEphoneUnRegThresholdExceed": ccmeEphoneUnRegThresholdExceed,
       "ccmeEPhoneDeceased": ccmeEPhoneDeceased,
       "ccmeEPhoneRegFailed": ccmeEPhoneRegFailed,
       "ccmeEphoneLoginFailed": ccmeEphoneLoginFailed,
       "ccmeNightServiceChangeNotif": ccmeNightServiceChangeNotif,
       "ccmeLivefeedMohFailedNotif": ccmeLivefeedMohFailedNotif,
       "ccmeMaxConferenceNotif": ccmeMaxConferenceNotif,
       "ccmeKeyEphoneRegChangeNotif": ccmeKeyEphoneRegChangeNotif,
       "ciscoCcmeMIBObjects": ciscoCcmeMIBObjects,
       "ccmeConfig": ccmeConfig,
       "ccmeEnabled": ccmeEnabled,
       "ccmeVersion": ccmeVersion,
       "ccmeIPAddressType": ccmeIPAddressType,
       "ccmeIPAddress": ccmeIPAddress,
       "ccmePortNumber": ccmePortNumber,
       "ccmeMaxEphones": ccmeMaxEphones,
       "ccmeMaxDirectoryNumber": ccmeMaxDirectoryNumber,
       "ccmeMaxConferences": ccmeMaxConferences,
       "ccmeMaxRedirect": ccmeMaxRedirect,
       "ccmeScriptName": ccmeScriptName,
       "ccmeVoiceMailNumber": ccmeVoiceMailNumber,
       "ccmeMwiRelay": ccmeMwiRelay,
       "ccmeMwiExpires": ccmeMwiExpires,
       "ccmeTransferSystem": ccmeTransferSystem,
       "ccmeTimeFormat": ccmeTimeFormat,
       "ccmeDateFormat": ccmeDateFormat,
       "ccmeUrlforServicesBtn": ccmeUrlforServicesBtn,
       "ccmeUrlforDirectoriesBtn": ccmeUrlforDirectoriesBtn,
       "ccmeMohFlashFile": ccmeMohFlashFile,
       "ccmeMohMulticastFromFlashEnabled": ccmeMohMulticastFromFlashEnabled,
       "ccmeMohFlashMulticastIPAddr": ccmeMohFlashMulticastIPAddr,
       "ccmeMohFlashMulticastPortNum": ccmeMohFlashMulticastPortNum,
       "ccmePhoneFirmwareTable": ccmePhoneFirmwareTable,
       "ccmePhoneFirmwareEntry": ccmePhoneFirmwareEntry,
       "ccmePhoneFirmwareIndex": ccmePhoneFirmwareIndex,
       "ccmePhoneType": ccmePhoneType,
       "ccmePhoneFirmwareRev": ccmePhoneFirmwareRev,
       "ccmeTransferPatternTable": ccmeTransferPatternTable,
       "ccmeTransferPatternEntry": ccmeTransferPatternEntry,
       "ccmeTransferPatternIndex": ccmeTransferPatternIndex,
       "ccmeTransferPattern": ccmeTransferPattern,
       "ccmeTransferPatternType": ccmeTransferPatternType,
       "ccmeWebGUIEditEnabled": ccmeWebGUIEditEnabled,
       "ccmeWebGUITimeEnabled": ccmeWebGUITimeEnabled,
       "ccmeAfterHrsBlockPatternTable": ccmeAfterHrsBlockPatternTable,
       "ccmeAfterHrsBlockPatternEntry": ccmeAfterHrsBlockPatternEntry,
       "ccmeAfterHrsBlockPatternTag": ccmeAfterHrsBlockPatternTag,
       "ccmeAfterHrsBlockPattern": ccmeAfterHrsBlockPattern,
       "ccmeAfterHrsBlockPatternAllTime": ccmeAfterHrsBlockPatternAllTime,
       "ccmeAfterHrsBlockDateTable": ccmeAfterHrsBlockDateTable,
       "ccmeAfterHrsBlockDateEntry": ccmeAfterHrsBlockDateEntry,
       "ccmeAfterHrsBlockDateIndex": ccmeAfterHrsBlockDateIndex,
       "ccmeAfterHrsBlockDateMonth": ccmeAfterHrsBlockDateMonth,
       "ccmeAfterHrsBlockDate": ccmeAfterHrsBlockDate,
       "ccmeAfterHrsBlockDateStartHour": ccmeAfterHrsBlockDateStartHour,
       "ccmeAfterHrsBlockDateStartMin": ccmeAfterHrsBlockDateStartMin,
       "ccmeAfterHrsBlockDateStopHour": ccmeAfterHrsBlockDateStopHour,
       "ccmeAfterHrsBlockDateStopMin": ccmeAfterHrsBlockDateStopMin,
       "ccmeAfterHrsBlockDayTable": ccmeAfterHrsBlockDayTable,
       "ccmeAfterHrsBlockDayEntry": ccmeAfterHrsBlockDayEntry,
       "ccmeAfterHrsBlockDayIndex": ccmeAfterHrsBlockDayIndex,
       "ccmeAfterHrsBlockDay": ccmeAfterHrsBlockDay,
       "ccmeAfterHrsBlockDayStartHour": ccmeAfterHrsBlockDayStartHour,
       "ccmeAfterHrsBlockDayStartMin": ccmeAfterHrsBlockDayStartMin,
       "ccmeAfterHrsBlockDayStopHour": ccmeAfterHrsBlockDayStopHour,
       "ccmeAfterHrsBlockDayStopMin": ccmeAfterHrsBlockDayStopMin,
       "ccmeNightServiceCode": ccmeNightServiceCode,
       "ccmeNightServiceDateTable": ccmeNightServiceDateTable,
       "ccmeNightServiceDateEntry": ccmeNightServiceDateEntry,
       "ccmeNightServiceDateIndex": ccmeNightServiceDateIndex,
       "ccmeNightServiceDateMonth": ccmeNightServiceDateMonth,
       "ccmeNightServiceDate": ccmeNightServiceDate,
       "ccmeNightServiceDateStartHour": ccmeNightServiceDateStartHour,
       "ccmeNightServiceDateStartMin": ccmeNightServiceDateStartMin,
       "ccmeNightServiceDateStopHour": ccmeNightServiceDateStopHour,
       "ccmeNightServiceDateStopMin": ccmeNightServiceDateStopMin,
       "ccmeNightServiceDayTable": ccmeNightServiceDayTable,
       "ccmeNightServiceDayEntry": ccmeNightServiceDayEntry,
       "ccmeNightServiceDayIndex": ccmeNightServiceDayIndex,
       "ccmeNightServiceDay": ccmeNightServiceDay,
       "ccmeNightServiceDayStartHour": ccmeNightServiceDayStartHour,
       "ccmeNightServiceDayStartMin": ccmeNightServiceDayStartMin,
       "ccmeNightServiceDayStopHour": ccmeNightServiceDayStopHour,
       "ccmeNightServiceDayStopMin": ccmeNightServiceDayStopMin,
       "ccmeFXOHookFlashEnabled": ccmeFXOHookFlashEnabled,
       "ccmeSecondaryDialTonePrefix": ccmeSecondaryDialTonePrefix,
       "ccmeWebAdminSystemUser": ccmeWebAdminSystemUser,
       "ccmeWebAdminCustomerUser": ccmeWebAdminCustomerUser,
       "ccmeSystemMessage": ccmeSystemMessage,
       "ccmeDialplanPatternTable": ccmeDialplanPatternTable,
       "ccmeDialplanPatternEntry": ccmeDialplanPatternEntry,
       "ccmeDialplanPatternIndex": ccmeDialplanPatternIndex,
       "ccmeDialplanPatternTag": ccmeDialplanPatternTag,
       "ccmeDialplanExtLength": ccmeDialplanExtLength,
       "ccmeDialplanPattern": ccmeDialplanPattern,
       "ccmeDialplanExtPattern": ccmeDialplanExtPattern,
       "ccmeDialplanAllowRegiEnabled": ccmeDialplanAllowRegiEnabled,
       "ccmeKeepAliveTimeout": ccmeKeepAliveTimeout,
       "ccmeInterDigitTimeout": ccmeInterDigitTimeout,
       "ccmeBusyTimeout": ccmeBusyTimeout,
       "ccmeAlertTimeout": ccmeAlertTimeout,
       "ccmeEphoneConfTable": ccmeEphoneConfTable,
       "ccmeEphoneConfEntry": ccmeEphoneConfEntry,
       "ccmeEphoneTag": ccmeEphoneTag,
       "ccmeEphoneIpAddressType": ccmeEphoneIpAddressType,
       "ccmeEphoneIpAddress": ccmeEphoneIpAddress,
       "ccmeEphoneMacAddress": ccmeEphoneMacAddress,
       "ccmeEphoneModel": ccmeEphoneModel,
       "ccmeEphoneUsername": ccmeEphoneUsername,
       "ccmeEphoneKeepAlive": ccmeEphoneKeepAlive,
       "ccmeEphoneAutoLineOut": ccmeEphoneAutoLineOut,
       "ccmeEphonePagingDn": ccmeEphonePagingDn,
       "ccmeEphoneAddon": ccmeEphoneAddon,
       "ccmeEphoneTemplate": ccmeEphoneTemplate,
       "ccmeEphonePagingPolicy": ccmeEphonePagingPolicy,
       "ccmeEphoneKeyPhone": ccmeEphoneKeyPhone,
       "ccmeEphoneAutoLineInEnabled": ccmeEphoneAutoLineInEnabled,
       "ccmeEphoneAftHrsBlkExmptEnabled": ccmeEphoneAftHrsBlkExmptEnabled,
       "ccmeEphoneNightBellSvcEnabled": ccmeEphoneNightBellSvcEnabled,
       "ccmeEphoneKeepConfEnabled": ccmeEphoneKeepConfEnabled,
       "ccmeEphonePrimaryDn": ccmeEphonePrimaryDn,
       "ccmeEMUserProfileTag": ccmeEMUserProfileTag,
       "ccmeEMLogOutProfileTag": ccmeEMLogOutProfileTag,
       "ccmeEphoneSpeedDialConfTable": ccmeEphoneSpeedDialConfTable,
       "ccmeEphoneSpeedDialConfEntry": ccmeEphoneSpeedDialConfEntry,
       "ccmeEphoneSpeedDialTableIndex": ccmeEphoneSpeedDialTableIndex,
       "ccmeEphoneSpeedDialTag": ccmeEphoneSpeedDialTag,
       "ccmeEphoneSpeedDialNumber": ccmeEphoneSpeedDialNumber,
       "ccmeEphoneSpeedDialLabel": ccmeEphoneSpeedDialLabel,
       "ccmeEphoneFastDialConfTable": ccmeEphoneFastDialConfTable,
       "ccmeEphoneFastDialConfEntry": ccmeEphoneFastDialConfEntry,
       "ccmeEphoneFastDialTableIndex": ccmeEphoneFastDialTableIndex,
       "ccmeEphoneFastDialNumber": ccmeEphoneFastDialNumber,
       "ccmeEphoneFastDialName": ccmeEphoneFastDialName,
       "ccmeEphoneBtnDNAssocConfTable": ccmeEphoneBtnDNAssocConfTable,
       "ccmeEphoneBtnDNAssocConfEntry": ccmeEphoneBtnDNAssocConfEntry,
       "ccmeEphoneButtonNumber": ccmeEphoneButtonNumber,
       "ccmeEphoneOverlayDN": ccmeEphoneOverlayDN,
       "ccmeEphoneDnConfigTable": ccmeEphoneDnConfigTable,
       "ccmeEphoneDnConfigEntry": ccmeEphoneDnConfigEntry,
       "ccmeEphoneDnTag": ccmeEphoneDnTag,
       "ccmeEphoneDnType": ccmeEphoneDnType,
       "ccmeEphoneDnMode": ccmeEphoneDnMode,
       "ccmeEphoneDnPriNum": ccmeEphoneDnPriNum,
       "ccmeEphoneDnSecNum": ccmeEphoneDnSecNum,
       "ccmeEphoneDnName": ccmeEphoneDnName,
       "ccmeEphoneDnLabel": ccmeEphoneDnLabel,
       "ccmeEphoneDnPriPref": ccmeEphoneDnPriPref,
       "ccmeEphoneDnSecPref": ccmeEphoneDnSecPref,
       "ccmeEphoneDnCFBusyNum": ccmeEphoneDnCFBusyNum,
       "ccmeEphoneDnCFAllNum": ccmeEphoneDnCFAllNum,
       "ccmeEphoneDnCFNoAnNum": ccmeEphoneDnCFNoAnNum,
       "ccmeEphoneDnCFNoAnTo": ccmeEphoneDnCFNoAnTo,
       "ccmeEphoneDnMwiCapability": ccmeEphoneDnMwiCapability,
       "ccmeEphoneDnHuntstop": ccmeEphoneDnHuntstop,
       "ccmeEphoneDnHuntstopCh": ccmeEphoneDnHuntstopCh,
       "ccmeEphoneDnHoldAltTo": ccmeEphoneDnHoldAltTo,
       "ccmeEphoneDnHoldAltType": ccmeEphoneDnHoldAltType,
       "ccmeEphoneDnMwiSipSubscrEnabled": ccmeEphoneDnMwiSipSubscrEnabled,
       "ccmeEphoneDnScriptName": ccmeEphoneDnScriptName,
       "ccmeNotificationEnable": ccmeNotificationEnable,
       "ccmeSysTrapSeverity": ccmeSysTrapSeverity,
       "ccmeSysNotificationReason": ccmeSysNotificationReason,
       "ccmeEphoneUnRegThreshold": ccmeEphoneUnRegThreshold,
       "ccmeEphoneTrapReason": ccmeEphoneTrapReason,
       "ccmeUserAutoLogoutTo": ccmeUserAutoLogoutTo,
       "ccmeUserLoginDeactivateTime": ccmeUserLoginDeactivateTime,
       "ccmeMwiSipServerIpAddress": ccmeMwiSipServerIpAddress,
       "ccmeMwiSipServerTransportType": ccmeMwiSipServerTransportType,
       "ccmeMwiSipServerPortNumber": ccmeMwiSipServerPortNumber,
       "ccmeMwiSipServerRegE164Enabled": ccmeMwiSipServerRegE164Enabled,
       "ccmeMwiSipSvrUnsolicitedEnabled": ccmeMwiSipSvrUnsolicitedEnabled,
       "ccmeCorConfTable": ccmeCorConfTable,
       "ccmeCorConfEntry": ccmeCorConfEntry,
       "ccmeCorTableIndex": ccmeCorTableIndex,
       "ccmeCorTag": ccmeCorTag,
       "ccmeCorListName": ccmeCorListName,
       "ccmeCorScope": ccmeCorScope,
       "ccmeCorDirection": ccmeCorDirection,
       "ccmeCorStartingNumber": ccmeCorStartingNumber,
       "ccmeCorEndingNumber": ccmeCorEndingNumber,
       "ccmeCorVoiceRegPoolNumber": ccmeCorVoiceRegPoolNumber,
       "ccmeCorListDefaultEnabled": ccmeCorListDefaultEnabled,
       "ccmeLoopbackDnConfTable": ccmeLoopbackDnConfTable,
       "ccmeLoopbackDnConfEntry": ccmeLoopbackDnConfEntry,
       "ccmeLoopbackDnTag": ccmeLoopbackDnTag,
       "ccmeLoopbackDnforward": ccmeLoopbackDnforward,
       "ccmeLoopbackDnStrip": ccmeLoopbackDnStrip,
       "ccmeLoopbackDnPrefix": ccmeLoopbackDnPrefix,
       "ccmeLoopbackDnSuffix": ccmeLoopbackDnSuffix,
       "ccmeLoopbackDnRetryTo": ccmeLoopbackDnRetryTo,
       "ccmeLoopbackDnAutoCon": ccmeLoopbackDnAutoCon,
       "ccmeLoopbackDnCodec": ccmeLoopbackDnCodec,
       "ccmeIntercomDnConfTable": ccmeIntercomDnConfTable,
       "ccmeIntercomDnConfEntry": ccmeIntercomDnConfEntry,
       "ccmeIntercomDnTag": ccmeIntercomDnTag,
       "ccmeIntercomDnExtensionNum": ccmeIntercomDnExtensionNum,
       "ccmeIntercomDnBargeInEnabled": ccmeIntercomDnBargeInEnabled,
       "ccmeIntercomDnAutoAnsEnabled": ccmeIntercomDnAutoAnsEnabled,
       "ccmeIntercomDnLabel": ccmeIntercomDnLabel,
       "ccmeMohMulticastIpAddress": ccmeMohMulticastIpAddress,
       "ccmeMohMulticastPortNumber": ccmeMohMulticastPortNumber,
       "ccmeMohMulticastRoute": ccmeMohMulticastRoute,
       "ccmeMohFlashMulticastIPAddrType": ccmeMohFlashMulticastIPAddrType,
       "ccmeMohMulticastIpAddressType": ccmeMohMulticastIpAddressType,
       "ccmeEMUserDirNumConfTable": ccmeEMUserDirNumConfTable,
       "ccmeEMUserDirNumConfEntry": ccmeEMUserDirNumConfEntry,
       "ccmEMUserProfileDirNumIndex": ccmEMUserProfileDirNumIndex,
       "ccmeEMUserDirNumTag": ccmeEMUserDirNumTag,
       "ccmeEMUserDirNum": ccmeEMUserDirNum,
       "ccmeEMUserDirNumOverlay": ccmeEMUserDirNumOverlay,
       "ccmeEMLogoutDirNumConfTable": ccmeEMLogoutDirNumConfTable,
       "ccmeEMLogoutDirNumConfEntry": ccmeEMLogoutDirNumConfEntry,
       "ccmEMLogOutProfileDirNumIndex": ccmEMLogOutProfileDirNumIndex,
       "ccmeEMLogoutDirNumTag": ccmeEMLogoutDirNumTag,
       "ccmeEMLogoutDirNum": ccmeEMLogoutDirNum,
       "ccmeEMLogoutDirNumOverlay": ccmeEMLogoutDirNumOverlay,
       "ccmeActiveStats": ccmeActiveStats,
       "ccmeEphoneCallLegs": ccmeEphoneCallLegs,
       "ccmeEphoneTot": ccmeEphoneTot,
       "ccmeEphoneTotRegistered": ccmeEphoneTotRegistered,
       "ccmeEphoneTotKeyPhConfigured": ccmeEphoneTotKeyPhConfigured,
       "ccmeEphoneTotKeyPhRegistered": ccmeEphoneTotKeyPhRegistered,
       "ccmeEphoneActTable": ccmeEphoneActTable,
       "ccmeEphoneActEntry": ccmeEphoneActEntry,
       "ccmeEphoneDeviceName": ccmeEphoneDeviceName,
       "ccmeEphoneRegState": ccmeEphoneRegState,
       "ccmeEphoneActiveDN": ccmeEphoneActiveDN,
       "ccmeEphoneActivityStatus": ccmeEphoneActivityStatus,
       "ccmeEphoneKeepAliveCnt": ccmeEphoneKeepAliveCnt,
       "ccmeEphonePendingReset": ccmeEphonePendingReset,
       "ccmeEphoneRegTime": ccmeEphoneRegTime,
       "ccmeEphoneCurrentFirmwareRev": ccmeEphoneCurrentFirmwareRev,
       "ccmeEphonePreviousFirmwareRev": ccmeEphonePreviousFirmwareRev,
       "ccmeEphoneLastError": ccmeEphoneLastError,
       "ccmeEphoneObservedType": ccmeEphoneObservedType,
       "ccmeEphoneLoginStatus": ccmeEphoneLoginStatus,
       "ccmeEphoneDnDStatus": ccmeEphoneDnDStatus,
       "ccmeEphoneDebugStatus": ccmeEphoneDebugStatus,
       "ccmeEphoneMediaActive": ccmeEphoneMediaActive,
       "ccmeEphoneTAPIClient": ccmeEphoneTAPIClient,
       "ccmeEphoneMediaCapability": ccmeEphoneMediaCapability,
       "ccmeEphoneRemote": ccmeEphoneRemote,
       "ccmeMohSource": ccmeMohSource,
       "ccmeNightServiceEnabled": ccmeNightServiceEnabled,
       "ccmeEMphoneTot": ccmeEMphoneTot,
       "ccmeEMphoneTotRegistered": ccmeEMphoneTotRegistered,
       "ccmeHistoryStats": ccmeHistoryStats,
       "ccmeEphoneDnChStatsHistoryTable": ccmeEphoneDnChStatsHistoryTable,
       "ccmeEphoneDnChStatsHistoryEntry": ccmeEphoneDnChStatsHistoryEntry,
       "ccmeEphoneDnChNum": ccmeEphoneDnChNum,
       "ccmeEphoneDnChIncoming": ccmeEphoneDnChIncoming,
       "ccmeEphoneDnChInAnswered": ccmeEphoneDnChInAnswered,
       "ccmeEphoneDnChOutbound": ccmeEphoneDnChOutbound,
       "ccmeEphoneDnChOutAnswered": ccmeEphoneDnChOutAnswered,
       "ccmeEphoneDnChOutBusy": ccmeEphoneDnChOutBusy,
       "ccmeEphoneDnChDiscAtConn": ccmeEphoneDnChDiscAtConn,
       "ccmeEphoneDnChDiscAtAlert": ccmeEphoneDnChDiscAtAlert,
       "ccmeEphoneDnChDiscAtHold": ccmeEphoneDnChDiscAtHold,
       "ccmeEphoneDnChDiscAtRing": ccmeEphoneDnChDiscAtRing,
       "ccmeEphoneDnChDiscCauseNearEnd": ccmeEphoneDnChDiscCauseNearEnd,
       "ccmeEphoneDnChDiscCauseFarEnd": ccmeEphoneDnChDiscCauseFarEnd,
       "ciscoCcmeMIBConform": ciscoCcmeMIBConform,
       "ciscoCcmeMIBCompliances": ciscoCcmeMIBCompliances,
       "ciscoCcmeMIBCompliance": ciscoCcmeMIBCompliance,
       "ciscoCcmeMIBComplianceRev1": ciscoCcmeMIBComplianceRev1,
       "ciscoCcmeMIBComplianceRev2": ciscoCcmeMIBComplianceRev2,
       "ciscoCcmeMIBGroups": ciscoCcmeMIBGroups,
       "ccmeConfigGroup": ccmeConfigGroup,
       "ccmeActiveStatsGroup": ccmeActiveStatsGroup,
       "ccmeHistoryStatsGroup": ccmeHistoryStatsGroup,
       "ccmeNotifGroup": ccmeNotifGroup,
       "ccmeConfigGroup1": ccmeConfigGroup1,
       "ccmeConfigGroupEM": ccmeConfigGroupEM,
       "ccmeActiveStatsGroupEM": ccmeActiveStatsGroupEM}
)
