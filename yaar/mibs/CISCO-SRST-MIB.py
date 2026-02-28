# SNMP MIB module (CISCO-SRST-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SRST-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:05:17 2026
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

(CountryCode,
 CvE164Address) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CountryCode",
    "CvE164Address")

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
 PhysAddress,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoSrstMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 441)
)
if mibBuilder.loadTexts:
    ciscoSrstMIB.setRevisions(
        ("2007-02-27 00:00",
         "2005-06-20 00:00")
    )
if mibBuilder.loadTexts:
    ciscoSrstMIB.setLastUpdated("200702270000Z")
if mibBuilder.loadTexts:
    ciscoSrstMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSrstMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ccme-srst@cisco.com")
if mibBuilder.loadTexts:
    ciscoSrstMIB.setDescription("This MIB allows management of Cisco Survivable Remote Site Telephony (SRST) feature in Cisco IOS. SRST is an optional software feature that provides Cisco CallManager with fallback support for Cisco IP phones attached to a Cisco router on a local network. The CISCO-CCME-MIB provides management of Cisco CallManager Express (CCME) feature in Cisco IOS. CCME is an optional software feature that enables Cisco routers to deliver IP telephony services for small office environment. Ephone, ephoneDN, button association tables are common to both CCME and SRST MIBs and are defined in CISCO-CCME-MIB. Ephone specific notifications which are common to CCME and SRST are also defined in CISCO-CCME-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



class SrstOperType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("inactive", 2))
    )

    if mibBuilder.loadTexts:
        description = "Operational SRST states. Valid values are : active(1) SRST is active inactive(2) SRST is inactive "


# MIB Managed Objects in the order of their OIDs

_CiscoSrstMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoSrstMIBNotifications = _CiscoSrstMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 0)
)
_CiscoSrstMIBObjects_ObjectIdentity = ObjectIdentity
ciscoSrstMIBObjects = _CiscoSrstMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1)
)
_CsrstGlobal_ObjectIdentity = ObjectIdentity
csrstGlobal = _CsrstGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 1)
)
_CsrstConf_ObjectIdentity = ObjectIdentity
csrstConf = _CsrstConf_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2)
)
_CsrstEnabled_Type = TruthValue
_CsrstEnabled_Object = MibScalar
csrstEnabled = _CsrstEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 1),
    _CsrstEnabled_Type()
)
csrstEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstEnabled.setStatus("current")
if mibBuilder.loadTexts:
    csrstEnabled.setDescription("Cisco SRST support is enabled or disabled. When enabled, the router is in fallback mode to provide call-handling support to IP phones. If disabled, all of the objects in this group have no significance.")


class _CsrstVersion_Type(SnmpAdminString):
    """Custom type csrstVersion based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CsrstVersion_Type.__name__ = "SnmpAdminString"
_CsrstVersion_Object = MibScalar
csrstVersion = _CsrstVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 2),
    _CsrstVersion_Type()
)
csrstVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstVersion.setStatus("current")
if mibBuilder.loadTexts:
    csrstVersion.setDescription("Cisco SRST version.")
_CsrstIPAddressType_Type = InetAddressType
_CsrstIPAddressType_Object = MibScalar
csrstIPAddressType = _CsrstIPAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 3),
    _CsrstIPAddressType_Type()
)
csrstIPAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstIPAddressType.setStatus("current")
if mibBuilder.loadTexts:
    csrstIPAddressType.setDescription("Internet address type governing the address type format for one or more InetAddress objects in this MIB. The associated InetAddress objects' description will refer back to this type object as appropriate. ")
_CsrstIPAddress_Type = InetAddress
_CsrstIPAddress_Object = MibScalar
csrstIPAddress = _CsrstIPAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 4),
    _CsrstIPAddress_Type()
)
csrstIPAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstIPAddress.setStatus("current")
if mibBuilder.loadTexts:
    csrstIPAddress.setDescription("Cisco SRST IP address for the router to receive messages from IP phones, typically one of the addresses of an Ethernet port of the router. The type of IP address used here is indicated by the csrstSysIPAddressType object. ")


class _CsrstPortNumber_Type(InetPortNumber):
    """Custom type csrstPortNumber based on InetPortNumber"""
    defaultValue = 2000

    subtypeSpec = InetPortNumber.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(2000, 9999),
    )


_CsrstPortNumber_Type.__name__ = "InetPortNumber"
_CsrstPortNumber_Object = MibScalar
csrstPortNumber = _CsrstPortNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 5),
    _CsrstPortNumber_Type()
)
csrstPortNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstPortNumber.setStatus("current")
if mibBuilder.loadTexts:
    csrstPortNumber.setDescription("This object indicates the TCP port number to use for Skinny Client Control Protocol (SCCP) and is range limited. This port also indicates through which IP phones communicate with SRST. ")
_CsrstMaxConferences_Type = Unsigned32
_CsrstMaxConferences_Object = MibScalar
csrstMaxConferences = _CsrstMaxConferences_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 6),
    _CsrstMaxConferences_Type()
)
csrstMaxConferences.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstMaxConferences.setStatus("current")
if mibBuilder.loadTexts:
    csrstMaxConferences.setDescription("Maximum number of simultaneous three-party conference calls configured on the router. Range is IOS version and platform dependent. With SRST Version 3.0 onwards, the following are the maximum values for each platform - Cisco 1751, Cisco 1760, Cisco 2600, Cisco 3640 - 8 conferences. Cisco 3660, Cisco 3725, Cisco 3745 - 16 conferences. Default is half the maximum number of simultaneous three-party conferences for each platform.")


class _CsrstMaxEphones_Type(Unsigned32):
    """Custom type csrstMaxEphones based on Unsigned32"""
    defaultValue = 0


_CsrstMaxEphones_Type.__name__ = "Unsigned32"
_CsrstMaxEphones_Object = MibScalar
csrstMaxEphones = _CsrstMaxEphones_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 7),
    _CsrstMaxEphones_Type()
)
csrstMaxEphones.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstMaxEphones.setStatus("current")
if mibBuilder.loadTexts:
    csrstMaxEphones.setDescription("Maximum number of Cisco IP phones configured on the SRST router. Range is IOS version and platform dependent. ")


class _CsrstMaxDN_Type(Unsigned32):
    """Custom type csrstMaxDN based on Unsigned32"""
    defaultValue = 0


_CsrstMaxDN_Type.__name__ = "Unsigned32"
_CsrstMaxDN_Object = MibScalar
csrstMaxDN = _CsrstMaxDN_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 8),
    _CsrstMaxDN_Type()
)
csrstMaxDN.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstMaxDN.setStatus("current")
if mibBuilder.loadTexts:
    csrstMaxDN.setDescription("Maximum number of IP phones extensions (ephone-dns) or directory number configured on this SRST router. Range is IOS version and platform dependent. Default is 0.")
_CsrstSipPhoneUnRegThreshold_Type = Unsigned32
_CsrstSipPhoneUnRegThreshold_Object = MibScalar
csrstSipPhoneUnRegThreshold = _CsrstSipPhoneUnRegThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 9),
    _CsrstSipPhoneUnRegThreshold_Type()
)
csrstSipPhoneUnRegThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csrstSipPhoneUnRegThreshold.setStatus("current")
if mibBuilder.loadTexts:
    csrstSipPhoneUnRegThreshold.setDescription("This object indicates a threshold for the number of SIP phones unregistered to SRST. This threshold is changeable by the NMS user. ")


class _CsrstCallFwdNoAnswer_Type(CvE164Address):
    """Custom type csrstCallFwdNoAnswer based on CvE164Address"""
    subtypeSpec = CvE164Address.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CsrstCallFwdNoAnswer_Type.__name__ = "CvE164Address"
_CsrstCallFwdNoAnswer_Object = MibScalar
csrstCallFwdNoAnswer = _CsrstCallFwdNoAnswer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 10),
    _CsrstCallFwdNoAnswer_Type()
)
csrstCallFwdNoAnswer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstCallFwdNoAnswer.setStatus("current")
if mibBuilder.loadTexts:
    csrstCallFwdNoAnswer.setReference("ITU-T E.164, Q.931 chapter 4.5.10")
if mibBuilder.loadTexts:
    csrstCallFwdNoAnswer.setDescription("Cisco SRST call forwarding number when a Cisco IP phone is not answered. This directory number is a fully qualified E.164 number.")
_CsrstCallFwdNoAnswerTo_Type = Unsigned32
_CsrstCallFwdNoAnswerTo_Object = MibScalar
csrstCallFwdNoAnswerTo = _CsrstCallFwdNoAnswerTo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 11),
    _CsrstCallFwdNoAnswerTo_Type()
)
csrstCallFwdNoAnswerTo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstCallFwdNoAnswerTo.setStatus("current")
if mibBuilder.loadTexts:
    csrstCallFwdNoAnswerTo.setUnits("seconds")
if mibBuilder.loadTexts:
    csrstCallFwdNoAnswerTo.setDescription("Timeout in seconds if a Cisco IP phone is not answered, Cisco SRST will call forward to another directory number. ")


class _CsrstCallFwdBusy_Type(CvE164Address):
    """Custom type csrstCallFwdBusy based on CvE164Address"""
    subtypeSpec = CvE164Address.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CsrstCallFwdBusy_Type.__name__ = "CvE164Address"
_CsrstCallFwdBusy_Object = MibScalar
csrstCallFwdBusy = _CsrstCallFwdBusy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 12),
    _CsrstCallFwdBusy_Type()
)
csrstCallFwdBusy.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstCallFwdBusy.setStatus("current")
if mibBuilder.loadTexts:
    csrstCallFwdBusy.setReference("ITU-T E.164, Q.931 chapter 4.5.10")
if mibBuilder.loadTexts:
    csrstCallFwdBusy.setDescription("Cisco SRST call forwarding number when a Cisco IP phone is busy. This directory number is a fully qualified E.164 number.")


class _CsrstMohFilename_Type(SnmpAdminString):
    """Custom type csrstMohFilename based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CsrstMohFilename_Type.__name__ = "SnmpAdminString"
_CsrstMohFilename_Object = MibScalar
csrstMohFilename = _CsrstMohFilename_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 13),
    _CsrstMohFilename_Type()
)
csrstMohFilename.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstMohFilename.setStatus("current")
if mibBuilder.loadTexts:
    csrstMohFilename.setDescription("Cisco SRST Music-On-Hold is enabled with file on flash, or disabled without a file on flash. MOH is enabled by default.")
_CsrstMohMulticastAddrType_Type = InetAddressType
_CsrstMohMulticastAddrType_Object = MibScalar
csrstMohMulticastAddrType = _CsrstMohMulticastAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 14),
    _CsrstMohMulticastAddrType_Type()
)
csrstMohMulticastAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstMohMulticastAddrType.setStatus("current")
if mibBuilder.loadTexts:
    csrstMohMulticastAddrType.setDescription("Internet address type governing the address type format for one or more InetAddress objects in this MIB. The associated InetAddress objects' description will refer back to this type object as appropriate. ")
_CsrstMohMulticastAddr_Type = InetAddress
_CsrstMohMulticastAddr_Object = MibScalar
csrstMohMulticastAddr = _CsrstMohMulticastAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 15),
    _CsrstMohMulticastAddr_Type()
)
csrstMohMulticastAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstMohMulticastAddr.setStatus("current")
if mibBuilder.loadTexts:
    csrstMohMulticastAddr.setDescription("This object indicates Cisco SRST Music-On-Hold Multicast IP address. When configured, this feature enables continuous IP multicast output of MOH from a Flash MOH file. This object has no significance if MOH is not configured. Default is the csrstIPAddress object for Cisco SRST. The type of IP address used here is indicated by the csrstMohMulticastAddrType object. ")


class _CsrstMohMulticastPort_Type(InetPortNumber):
    """Custom type csrstMohMulticastPort based on InetPortNumber"""
    defaultValue = 2000

    subtypeSpec = InetPortNumber.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(2000, 9999),
    )


_CsrstMohMulticastPort_Type.__name__ = "InetPortNumber"
_CsrstMohMulticastPort_Object = MibScalar
csrstMohMulticastPort = _CsrstMohMulticastPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 16),
    _CsrstMohMulticastPort_Type()
)
csrstMohMulticastPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstMohMulticastPort.setStatus("current")
if mibBuilder.loadTexts:
    csrstMohMulticastPort.setDescription("This object indicates Cisco SRST Music-On-Hold Multicast TCP port which is range limited. When configured, this feature enables continuous IP multicast output of MOH from a Flash MOH file. This object has no significance if MOH is not configured. ")


class _CsrstVoiceMailNumber_Type(CvE164Address):
    """Custom type csrstVoiceMailNumber based on CvE164Address"""
    subtypeSpec = CvE164Address.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CsrstVoiceMailNumber_Type.__name__ = "CvE164Address"
_CsrstVoiceMailNumber_Object = MibScalar
csrstVoiceMailNumber = _CsrstVoiceMailNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 17),
    _CsrstVoiceMailNumber_Type()
)
csrstVoiceMailNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstVoiceMailNumber.setStatus("current")
if mibBuilder.loadTexts:
    csrstVoiceMailNumber.setReference("ITU-T E.164, Q.931 chapter 4.5.10")
if mibBuilder.loadTexts:
    csrstVoiceMailNumber.setDescription("Cisco SRST voice mail number that is speed-dialed when the messages button on a Cisco IP phone is pressed. This voice mail number is a fully qualified E.164 number. If voice-mail number is not configured, this object will have a string length of 2 with the value '**'. ")


class _CsrstSystemMessagePrimary_Type(SnmpAdminString):
    """Custom type csrstSystemMessagePrimary based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CsrstSystemMessagePrimary_Type.__name__ = "SnmpAdminString"
_CsrstSystemMessagePrimary_Object = MibScalar
csrstSystemMessagePrimary = _CsrstSystemMessagePrimary_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 18),
    _CsrstSystemMessagePrimary_Type()
)
csrstSystemMessagePrimary.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstSystemMessagePrimary.setStatus("current")
if mibBuilder.loadTexts:
    csrstSystemMessagePrimary.setDescription("Cisco SRST system static text message that is displayed on Cisco IP phone during fallback. Length of text string is less than 32 characters. Default message is 'CM Fallback Service Operating'. ")


class _CsrstSystemMessageSecondary_Type(SnmpAdminString):
    """Custom type csrstSystemMessageSecondary based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 20),
    )


_CsrstSystemMessageSecondary_Type.__name__ = "SnmpAdminString"
_CsrstSystemMessageSecondary_Object = MibScalar
csrstSystemMessageSecondary = _CsrstSystemMessageSecondary_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 19),
    _CsrstSystemMessageSecondary_Type()
)
csrstSystemMessageSecondary.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstSystemMessageSecondary.setStatus("current")
if mibBuilder.loadTexts:
    csrstSystemMessageSecondary.setDescription("Cisco SRST system message that is displayed on Cisco IP phone that does not support static text message and have a limited display space during fallback. Length of text string is less than 20 characters. Default messages is 'CM Fallback Service'. ")


class _CsrstScriptName_Type(SnmpAdminString):
    """Custom type csrstScriptName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CsrstScriptName_Type.__name__ = "SnmpAdminString"
_CsrstScriptName_Object = MibScalar
csrstScriptName = _CsrstScriptName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 20),
    _CsrstScriptName_Type()
)
csrstScriptName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstScriptName.setStatus("current")
if mibBuilder.loadTexts:
    csrstScriptName.setDescription("Cisco SRST session-level IVR application script. This application can be written written in Tool Command Language (TCL) and is applied to all Cisco IP phone lines served by the SRST router. If no application script name is configured, the default built-in IOS application will be applied to all phone lines served by the SRST router and this object will be a zero-length string.")


class _CsrstSecondaryDialTone_Type(CvE164Address):
    """Custom type csrstSecondaryDialTone based on CvE164Address"""
    subtypeSpec = CvE164Address.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CsrstSecondaryDialTone_Type.__name__ = "CvE164Address"
_CsrstSecondaryDialTone_Object = MibScalar
csrstSecondaryDialTone = _CsrstSecondaryDialTone_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 21),
    _CsrstSecondaryDialTone_Type()
)
csrstSecondaryDialTone.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstSecondaryDialTone.setStatus("current")
if mibBuilder.loadTexts:
    csrstSecondaryDialTone.setDescription("Cisco SRST secondary dial tone digits. When a Cisco IP phone user dials a PSTN access prefix, defined by the secondary dial tone digits, the secondary dial tone is enabled. ")


class _CsrstTransferSystem_Type(Integer32):
    """Custom type csrstTransferSystem based on Integer32"""
    defaultValue = 3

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
          ("fullBlind", 2),
          ("fullConsult", 3),
          ("localConsult", 4))
    )


_CsrstTransferSystem_Type.__name__ = "Integer32"
_CsrstTransferSystem_Object = MibScalar
csrstTransferSystem = _CsrstTransferSystem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 22),
    _CsrstTransferSystem_Type()
)
csrstTransferSystem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstTransferSystem.setStatus("current")
if mibBuilder.loadTexts:
    csrstTransferSystem.setReference("ITU-T H.450.2 Call Transfers")
if mibBuilder.loadTexts:
    csrstTransferSystem.setDescription("Cisco SRST call transfer method using the ITU-T H.450.2 standard. Default setting is blind. blind - Calls are transferred without consultation using a single phone line and the Cisco proprietary method. fullBlind - Calls are transferred without consultation using H.450.2 standard methods. fullConsult - Calls are transferred using H.450.2 with consultation using the second phone line if available, or the calls fall back to full-blind if the second line is unavailable. localConsult - Calls are transferred with local consultation using the second phone line if available, or the calls fall back to blind for non- local consultation or transfer target. This mode is intended for use primarily in Voice over Frame Relay (VoFR) networks. ")


class _CsrstUserLocaleInfo_Type(CountryCode):
    """Custom type csrstUserLocaleInfo based on CountryCode"""
    defaultValue = OctetString("US")


_CsrstUserLocaleInfo_Type.__name__ = "CountryCode"
_CsrstUserLocaleInfo_Object = MibScalar
csrstUserLocaleInfo = _CsrstUserLocaleInfo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 23),
    _CsrstUserLocaleInfo_Type()
)
csrstUserLocaleInfo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstUserLocaleInfo.setStatus("deprecated")
if mibBuilder.loadTexts:
    csrstUserLocaleInfo.setDescription("Cisco SRST language for displays on Cisco IP phone by country. Deprecated and superseded by csrstUserLocaleInfoRev1, as current implementation supports 5 user locales at the same time. ")


class _CsrstDateFormat_Type(Integer32):
    """Custom type csrstDateFormat based on Integer32"""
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
          ("yyddmm", 3),
          ("yymmdd", 4))
    )


_CsrstDateFormat_Type.__name__ = "Integer32"
_CsrstDateFormat_Object = MibScalar
csrstDateFormat = _CsrstDateFormat_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 24),
    _CsrstDateFormat_Type()
)
csrstDateFormat.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstDateFormat.setStatus("current")
if mibBuilder.loadTexts:
    csrstDateFormat.setDescription("Date display format on Cisco IP phones in the Cisco SRST system. ")


class _CsrstTimeFormat_Type(Integer32):
    """Custom type csrstTimeFormat based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("twelveHour", 1),
          ("twentyFourHour", 2))
    )


_CsrstTimeFormat_Type.__name__ = "Integer32"
_CsrstTimeFormat_Object = MibScalar
csrstTimeFormat = _CsrstTimeFormat_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 25),
    _CsrstTimeFormat_Type()
)
csrstTimeFormat.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstTimeFormat.setStatus("current")
if mibBuilder.loadTexts:
    csrstTimeFormat.setDescription("Time dispay format on Cisco IP phones in the Cisco SRST system. 1 - 12 hour clock. 2 - 24 hour clock. ")


class _CsrstInterdigitTo_Type(Unsigned32):
    """Custom type csrstInterdigitTo based on Unsigned32"""
    defaultValue = 10


_CsrstInterdigitTo_Type.__name__ = "Unsigned32"
_CsrstInterdigitTo_Object = MibScalar
csrstInterdigitTo = _CsrstInterdigitTo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 26),
    _CsrstInterdigitTo_Type()
)
csrstInterdigitTo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstInterdigitTo.setStatus("current")
if mibBuilder.loadTexts:
    csrstInterdigitTo.setUnits("seconds")
if mibBuilder.loadTexts:
    csrstInterdigitTo.setDescription("Cisco SRST interdigit timeout duration in seconds for Cisco IP phones. ")


class _CsrstBusyTo_Type(Unsigned32):
    """Custom type csrstBusyTo based on Unsigned32"""
    defaultValue = 10


_CsrstBusyTo_Type.__name__ = "Unsigned32"
_CsrstBusyTo_Object = MibScalar
csrstBusyTo = _CsrstBusyTo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 27),
    _CsrstBusyTo_Type()
)
csrstBusyTo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstBusyTo.setStatus("current")
if mibBuilder.loadTexts:
    csrstBusyTo.setUnits("seconds")
if mibBuilder.loadTexts:
    csrstBusyTo.setDescription("Cisco SRST time in seconds before disconnect when destination is busy, without call-forwarding. ")


class _CsrstAlertTo_Type(Unsigned32):
    """Custom type csrstAlertTo based on Unsigned32"""
    defaultValue = 180


_CsrstAlertTo_Type.__name__ = "Unsigned32"
_CsrstAlertTo_Object = MibScalar
csrstAlertTo = _CsrstAlertTo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 28),
    _CsrstAlertTo_Type()
)
csrstAlertTo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstAlertTo.setStatus("current")
if mibBuilder.loadTexts:
    csrstAlertTo.setUnits("seconds")
if mibBuilder.loadTexts:
    csrstAlertTo.setDescription("Cisco SRST time in seconds before disconnect when call is not answered, without call-forwarding. ")
_CsrstXlateCalledNumber_Type = Unsigned32
_CsrstXlateCalledNumber_Object = MibScalar
csrstXlateCalledNumber = _CsrstXlateCalledNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 29),
    _CsrstXlateCalledNumber_Type()
)
csrstXlateCalledNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstXlateCalledNumber.setStatus("current")
if mibBuilder.loadTexts:
    csrstXlateCalledNumber.setDescription("This object indicates the tag of a corresponding translation rule, which utilizes the number-translation mechanism of the IOS to translate a called number on the Cisco SRST router. ")
_CsrstXlateCallingNumber_Type = Unsigned32
_CsrstXlateCallingNumber_Object = MibScalar
csrstXlateCallingNumber = _CsrstXlateCallingNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 30),
    _CsrstXlateCallingNumber_Type()
)
csrstXlateCallingNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstXlateCallingNumber.setStatus("current")
if mibBuilder.loadTexts:
    csrstXlateCallingNumber.setDescription("This object indicates the tag of a corresponding translation rule, which utilizes the number-translation mechanism of the IOS to translate a calling number on the Cisco SRST router.")
_CsrstAliasTable_Object = MibTable
csrstAliasTable = _CsrstAliasTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 31)
)
if mibBuilder.loadTexts:
    csrstAliasTable.setStatus("current")
if mibBuilder.loadTexts:
    csrstAliasTable.setDescription("A list of alias pattern configured on this SRST router. ")
_CsrstAliasEntry_Object = MibTableRow
csrstAliasEntry = _CsrstAliasEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 31, 1)
)
csrstAliasEntry.setIndexNames(
    (0, "CISCO-SRST-MIB", "csrstAliasIndex"),
)
if mibBuilder.loadTexts:
    csrstAliasEntry.setStatus("current")
if mibBuilder.loadTexts:
    csrstAliasEntry.setDescription("Information about a configured alias pattern. There is an entry in this table for each alias pattern configured on this device.")
_CsrstAliasIndex_Type = Unsigned32
_CsrstAliasIndex_Object = MibTableColumn
csrstAliasIndex = _CsrstAliasIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 31, 1, 1),
    _CsrstAliasIndex_Type()
)
csrstAliasIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csrstAliasIndex.setStatus("current")
if mibBuilder.loadTexts:
    csrstAliasIndex.setDescription("An index in sequential order that indicates an alias pattern configured on this SRST router. ")
_CsrstAliasTag_Type = Unsigned32
_CsrstAliasTag_Object = MibTableColumn
csrstAliasTag = _CsrstAliasTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 31, 1, 2),
    _CsrstAliasTag_Type()
)
csrstAliasTag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstAliasTag.setStatus("current")
if mibBuilder.loadTexts:
    csrstAliasTag.setDescription("A unique sequence number that indicates a particular alias pattern configured on this SRST router. ")


class _CsrstAliasNumPattern_Type(SnmpAdminString):
    """Custom type csrstAliasNumPattern based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CsrstAliasNumPattern_Type.__name__ = "SnmpAdminString"
_CsrstAliasNumPattern_Object = MibTableColumn
csrstAliasNumPattern = _CsrstAliasNumPattern_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 31, 1, 3),
    _CsrstAliasNumPattern_Type()
)
csrstAliasNumPattern.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstAliasNumPattern.setStatus("current")
if mibBuilder.loadTexts:
    csrstAliasNumPattern.setDescription("This object indicates the pattern to match the incoming telephone number. It may include wildcards. ")


class _CsrstAliasAltNumber_Type(SnmpAdminString):
    """Custom type csrstAliasAltNumber based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CsrstAliasAltNumber_Type.__name__ = "SnmpAdminString"
_CsrstAliasAltNumber_Object = MibTableColumn
csrstAliasAltNumber = _CsrstAliasAltNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 31, 1, 4),
    _CsrstAliasAltNumber_Type()
)
csrstAliasAltNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstAliasAltNumber.setStatus("current")
if mibBuilder.loadTexts:
    csrstAliasAltNumber.setDescription("This object indicates the alternate tele- phone number to route incoming calls to match the number pattern. This has to be a valid extension for an IP phone actively registered on the SRST router. ")
_CsrstAliasPreference_Type = Unsigned32
_CsrstAliasPreference_Object = MibTableColumn
csrstAliasPreference = _CsrstAliasPreference_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 31, 1, 5),
    _CsrstAliasPreference_Type()
)
csrstAliasPreference.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstAliasPreference.setStatus("current")
if mibBuilder.loadTexts:
    csrstAliasPreference.setDescription("This object indicates the preference value of the associated dial-peer. A value of 0 has the highest preference. ")
_CsrstAliasHuntStopEnabled_Type = TruthValue
_CsrstAliasHuntStopEnabled_Object = MibTableColumn
csrstAliasHuntStopEnabled = _CsrstAliasHuntStopEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 31, 1, 6),
    _CsrstAliasHuntStopEnabled_Type()
)
csrstAliasHuntStopEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstAliasHuntStopEnabled.setStatus("current")
if mibBuilder.loadTexts:
    csrstAliasHuntStopEnabled.setDescription("This object specifies that if hunt stop is enabled, after the caller tried the alternate number according to the alias pattern, it will stop call hunting. If hunt stop is disabled, it will rollover to another directory number if available. ")
_CsrstAccessCodeTable_Object = MibTable
csrstAccessCodeTable = _CsrstAccessCodeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 32)
)
if mibBuilder.loadTexts:
    csrstAccessCodeTable.setStatus("current")
if mibBuilder.loadTexts:
    csrstAccessCodeTable.setDescription("A list of access-code to trunk lines configured on this SRST router. ")
_CsrstAccessCodeEntry_Object = MibTableRow
csrstAccessCodeEntry = _CsrstAccessCodeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 32, 1)
)
csrstAccessCodeEntry.setIndexNames(
    (0, "CISCO-SRST-MIB", "csrstAccessCodeType"),
)
if mibBuilder.loadTexts:
    csrstAccessCodeEntry.setStatus("current")
if mibBuilder.loadTexts:
    csrstAccessCodeEntry.setDescription("Information about a configured access-code to trunk lines. There is an entry in this table for each access configured on this device.")


class _CsrstAccessCodeType_Type(Integer32):
    """Custom type csrstAccessCodeType based on Integer32"""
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
        *(("fxo", 1),
          ("em", 2),
          ("bri", 3),
          ("pri", 4))
    )


_CsrstAccessCodeType_Type.__name__ = "Integer32"
_CsrstAccessCodeType_Object = MibTableColumn
csrstAccessCodeType = _CsrstAccessCodeType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 32, 1, 1),
    _CsrstAccessCodeType_Type()
)
csrstAccessCodeType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstAccessCodeType.setStatus("current")
if mibBuilder.loadTexts:
    csrstAccessCodeType.setDescription("This object indicates the type of trunk line to which the access-code is applied to. The type of trunk lines can be fxo, e&m, bri, and pri. fxo - Enables a foreign exchange office (FXO) interface. em - Enables an analog ear and mouth (E&M) interface. bri - Enables a BRI interface. pri - Enables a PRI interface. ")


class _CsrstAccessCode_Type(SnmpAdminString):
    """Custom type csrstAccessCode based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CsrstAccessCode_Type.__name__ = "SnmpAdminString"
_CsrstAccessCode_Object = MibTableColumn
csrstAccessCode = _CsrstAccessCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 32, 1, 2),
    _CsrstAccessCode_Type()
)
csrstAccessCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstAccessCode.setStatus("current")
if mibBuilder.loadTexts:
    csrstAccessCode.setDescription("This object indicates the access-code to be applied to the corresponding trunk line by creating dial-peers. ")
_CsrstAccessCodeDIDEnabled_Type = TruthValue
_CsrstAccessCodeDIDEnabled_Object = MibTableColumn
csrstAccessCodeDIDEnabled = _CsrstAccessCodeDIDEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 32, 1, 3),
    _CsrstAccessCodeDIDEnabled_Type()
)
csrstAccessCodeDIDEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstAccessCodeDIDEnabled.setStatus("current")
if mibBuilder.loadTexts:
    csrstAccessCodeDIDEnabled.setDescription("This object indicates the direct-inward- dial on a POTS dial-peer is enabled or disabled. ")
_CsrstLimitDNTable_Object = MibTable
csrstLimitDNTable = _CsrstLimitDNTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 33)
)
if mibBuilder.loadTexts:
    csrstLimitDNTable.setStatus("current")
if mibBuilder.loadTexts:
    csrstLimitDNTable.setDescription("A list of configured limit-dn avail- able to each Cisco IP phone type on this SRST router. ")
_CsrstLimitDNEntry_Object = MibTableRow
csrstLimitDNEntry = _CsrstLimitDNEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 33, 1)
)
csrstLimitDNEntry.setIndexNames(
    (0, "CISCO-SRST-MIB", "csrstLimitDNType"),
)
if mibBuilder.loadTexts:
    csrstLimitDNEntry.setStatus("current")
if mibBuilder.loadTexts:
    csrstLimitDNEntry.setDescription("Information about a configured limit-dn. There is an entry in this table for each limit-dn configured for a Cisco phone type on this device. ")


class _CsrstLimitDNType_Type(Integer32):
    """Custom type csrstLimitDNType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("ipPhone7910", 1),
          ("ipPhone7935", 2),
          ("ipPhone7940", 3),
          ("ipPhone7960", 4),
          ("ipPhone7970", 5),
          ("ipPhone7936", 6))
    )


_CsrstLimitDNType_Type.__name__ = "Integer32"
_CsrstLimitDNType_Object = MibTableColumn
csrstLimitDNType = _CsrstLimitDNType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 33, 1, 1),
    _CsrstLimitDNType_Type()
)
csrstLimitDNType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstLimitDNType.setStatus("current")
if mibBuilder.loadTexts:
    csrstLimitDNType.setDescription("This object indicates the type of IP phone to which the limit-dn is applied to. ")
_CsrstLimitDN_Type = Unsigned32
_CsrstLimitDN_Object = MibTableColumn
csrstLimitDN = _CsrstLimitDN_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 33, 1, 2),
    _CsrstLimitDN_Type()
)
csrstLimitDN.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstLimitDN.setStatus("current")
if mibBuilder.loadTexts:
    csrstLimitDN.setDescription("This object indicates the maximum number of directory numbers available to each type of IP phone. The current range of maximum lines setting is from 1 to 34. The default is 34. DEFVAL { 34 } ")


class _CsrstNotificationEnabled_Type(TruthValue):
    """Custom type csrstNotificationEnabled based on TruthValue"""
    defaultValue = 2


_CsrstNotificationEnabled_Type.__name__ = "TruthValue"
_CsrstNotificationEnabled_Object = MibScalar
csrstNotificationEnabled = _CsrstNotificationEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 34),
    _CsrstNotificationEnabled_Type()
)
csrstNotificationEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csrstNotificationEnabled.setStatus("current")
if mibBuilder.loadTexts:
    csrstNotificationEnabled.setDescription("This variable indicates whether this system produces the SRST notifications. A false value will prevent SRST notifications from being generated by this system. ")


class _CsrstUserLocaleInfoRev1_Type(DisplayString):
    """Custom type csrstUserLocaleInfoRev1 based on DisplayString"""
    defaultValue = OctetString("US/US/US/US/US")

    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(14, 64),
    )


_CsrstUserLocaleInfoRev1_Type.__name__ = "DisplayString"
_CsrstUserLocaleInfoRev1_Object = MibScalar
csrstUserLocaleInfoRev1 = _CsrstUserLocaleInfoRev1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 2, 35),
    _CsrstUserLocaleInfoRev1_Type()
)
csrstUserLocaleInfoRev1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstUserLocaleInfoRev1.setStatus("current")
if mibBuilder.loadTexts:
    csrstUserLocaleInfoRev1.setDescription("Cisco SRST language for displays on Cisco IP phone by country. Every set of character separated by a forward slash ('/') represents one user-locale whose value may be any one of the following languages or one configured by the user. At the same time 5 user locales can be configured. --------------------------- | DE Germany | | DK Denmark | | ES Spain | | FR France | | IT Italy | | JP Japan | | NL Netherlands | | NO Norway | | PT Portugal | | RU Russian Federation | | SE Sweden | | US United States | --------------------------- Example: if csrstUserLocaleInfoRev1 returns 'DE/US/SE/FR/RU' then : UserLocale 1 = DE UserLocale 2 = US UserLocale 3 = SE UserLocale 4 = FR UserLocale 5 = RU ")
_CsrstActiveStats_ObjectIdentity = ObjectIdentity
csrstActiveStats = _CsrstActiveStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 3)
)
_CsrstState_Type = SrstOperType
_CsrstState_Object = MibScalar
csrstState = _CsrstState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 3, 1),
    _CsrstState_Type()
)
csrstState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstState.setStatus("current")
if mibBuilder.loadTexts:
    csrstState.setDescription("This object indicates the current state of Cisco SRST feature on this router. Active - At least one IP or SIP phone is registered Inactive - Cisco SRST has no IP or SIP phones registered This object has no significance if csrstEnabled object is disabled. ")
_CsrstSipPhoneCurrentRegistered_Type = Gauge32
_CsrstSipPhoneCurrentRegistered_Object = MibScalar
csrstSipPhoneCurrentRegistered = _CsrstSipPhoneCurrentRegistered_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 3, 2),
    _CsrstSipPhoneCurrentRegistered_Type()
)
csrstSipPhoneCurrentRegistered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstSipPhoneCurrentRegistered.setStatus("current")
if mibBuilder.loadTexts:
    csrstSipPhoneCurrentRegistered.setDescription("Total number of SIP phones currently registered to the SRST router. ")
_CsrstSipCallLegs_Type = Counter32
_CsrstSipCallLegs_Object = MibScalar
csrstSipCallLegs = _CsrstSipCallLegs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 3, 3),
    _CsrstSipCallLegs_Type()
)
csrstSipCallLegs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstSipCallLegs.setStatus("current")
if mibBuilder.loadTexts:
    csrstSipCallLegs.setDescription("Total number of SIP call legs routed through the SRST router since going active. This includes incoming and outgoing calls. ")
_CsrstTotalUpTime_Type = Counter32
_CsrstTotalUpTime_Object = MibScalar
csrstTotalUpTime = _CsrstTotalUpTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 3, 4),
    _CsrstTotalUpTime_Type()
)
csrstTotalUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstTotalUpTime.setStatus("current")
if mibBuilder.loadTexts:
    csrstTotalUpTime.setUnits("minutes")
if mibBuilder.loadTexts:
    csrstTotalUpTime.setDescription("Accumulated total number of minutes that router is active in SRST mode. ")
_CsrstSipConf_ObjectIdentity = ObjectIdentity
csrstSipConf = _CsrstSipConf_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 4)
)


class _CsrstSipRegSrvExpMax_Type(Integer32):
    """Custom type csrstSipRegSrvExpMax based on Integer32"""
    defaultValue = 3600

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(600, 86400),
    )


_CsrstSipRegSrvExpMax_Type.__name__ = "Integer32"
_CsrstSipRegSrvExpMax_Object = MibScalar
csrstSipRegSrvExpMax = _CsrstSipRegSrvExpMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 4, 1),
    _CsrstSipRegSrvExpMax_Type()
)
csrstSipRegSrvExpMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstSipRegSrvExpMax.setStatus("current")
if mibBuilder.loadTexts:
    csrstSipRegSrvExpMax.setUnits("seconds")
if mibBuilder.loadTexts:
    csrstSipRegSrvExpMax.setDescription("This object indicates the maximum expiration time for the SIP Registrar Server to timeout on a registration. ")


class _CsrstSipRegSrvExpMin_Type(Integer32):
    """Custom type csrstSipRegSrvExpMin based on Integer32"""
    defaultValue = 60

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(60, 3600),
    )


_CsrstSipRegSrvExpMin_Type.__name__ = "Integer32"
_CsrstSipRegSrvExpMin_Object = MibScalar
csrstSipRegSrvExpMin = _CsrstSipRegSrvExpMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 4, 2),
    _CsrstSipRegSrvExpMin_Type()
)
csrstSipRegSrvExpMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstSipRegSrvExpMin.setStatus("current")
if mibBuilder.loadTexts:
    csrstSipRegSrvExpMin.setUnits("seconds")
if mibBuilder.loadTexts:
    csrstSipRegSrvExpMin.setDescription("This object indicates the minimum expiration time for the SIP Registrar Server to timeout on a registration. ")


class _CsrstSipIp2IpGlobalEnabled_Type(TruthValue):
    """Custom type csrstSipIp2IpGlobalEnabled based on TruthValue"""
    defaultValue = 2


_CsrstSipIp2IpGlobalEnabled_Type.__name__ = "TruthValue"
_CsrstSipIp2IpGlobalEnabled_Object = MibScalar
csrstSipIp2IpGlobalEnabled = _CsrstSipIp2IpGlobalEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 4, 3),
    _CsrstSipIp2IpGlobalEnabled_Type()
)
csrstSipIp2IpGlobalEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstSipIp2IpGlobalEnabled.setStatus("current")
if mibBuilder.loadTexts:
    csrstSipIp2IpGlobalEnabled.setDescription("This object indicates whether voip calls are re-directed ip to ip globally. ")


class _CsrstSipSend300MultSupport_Type(Integer32):
    """Custom type csrstSipSend300MultSupport based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("bestMatch", 1),
          ("longestMatch", 2))
    )


_CsrstSipSend300MultSupport_Type.__name__ = "Integer32"
_CsrstSipSend300MultSupport_Object = MibScalar
csrstSipSend300MultSupport = _CsrstSipSend300MultSupport_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 4, 4),
    _CsrstSipSend300MultSupport_Type()
)
csrstSipSend300MultSupport.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstSipSend300MultSupport.setStatus("current")
if mibBuilder.loadTexts:
    csrstSipSend300MultSupport.setDescription("This object indicates whether the redirect contact order is best or longest match. This applies globally for SIP. bestMatch - Uses the current system configuration to set the order of contacts. longestMatch - Sets the contact order by using the destination pattern longest match first, and then the second longest match, the third longest match, etc.. ")
_CsrstSipVoRegPoolTable_Object = MibTable
csrstSipVoRegPoolTable = _CsrstSipVoRegPoolTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 4, 5)
)
if mibBuilder.loadTexts:
    csrstSipVoRegPoolTable.setStatus("current")
if mibBuilder.loadTexts:
    csrstSipVoRegPoolTable.setDescription("This table contains general information about the configured voice register pool for SIP endpoints (dial-peers) on this SRST router. ")
_CsrstSipVoRegPoolEntry_Object = MibTableRow
csrstSipVoRegPoolEntry = _CsrstSipVoRegPoolEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 4, 5, 1)
)
csrstSipVoRegPoolEntry.setIndexNames(
    (0, "CISCO-SRST-MIB", "csrstSipVoRegPoolTag"),
)
if mibBuilder.loadTexts:
    csrstSipVoRegPoolEntry.setStatus("current")
if mibBuilder.loadTexts:
    csrstSipVoRegPoolEntry.setDescription("Information about a configured voice register pool for SIP dial-peers. There is an entry in this table for each voice register pool configured on this device. ")
_CsrstSipVoRegPoolTag_Type = Unsigned32
_CsrstSipVoRegPoolTag_Object = MibTableColumn
csrstSipVoRegPoolTag = _CsrstSipVoRegPoolTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 4, 5, 1, 1),
    _CsrstSipVoRegPoolTag_Type()
)
csrstSipVoRegPoolTag.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csrstSipVoRegPoolTag.setStatus("current")
if mibBuilder.loadTexts:
    csrstSipVoRegPoolTag.setDescription("A unique identifier tag configured for a voice register pool entry. ")


class _CsrstSipNetId_Type(SnmpAdminString):
    """Custom type csrstSipNetId based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CsrstSipNetId_Type.__name__ = "SnmpAdminString"
_CsrstSipNetId_Object = MibTableColumn
csrstSipNetId = _CsrstSipNetId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 4, 5, 1, 2),
    _CsrstSipNetId_Type()
)
csrstSipNetId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstSipNetId.setStatus("current")
if mibBuilder.loadTexts:
    csrstSipNetId.setDescription("This object indicates the network ident- ification information of the SIP voice register pool configured on this router. This object can be the network Id, IP address, or MAC address. ")
_CsrstSipVoRegPoolIpAddrType_Type = InetAddressType
_CsrstSipVoRegPoolIpAddrType_Object = MibTableColumn
csrstSipVoRegPoolIpAddrType = _CsrstSipVoRegPoolIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 4, 5, 1, 3),
    _CsrstSipVoRegPoolIpAddrType_Type()
)
csrstSipVoRegPoolIpAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstSipVoRegPoolIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    csrstSipVoRegPoolIpAddrType.setDescription("Internet address type governing the address type format for one or more InetAddress objects in this MIB. The associated InetAddress objects' description will refer back to this type object as appropriate. ")
_CsrstSipNetMask_Type = InetAddress
_CsrstSipNetMask_Object = MibTableColumn
csrstSipNetMask = _CsrstSipNetMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 4, 5, 1, 4),
    _CsrstSipNetMask_Type()
)
csrstSipNetMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstSipNetMask.setStatus("current")
if mibBuilder.loadTexts:
    csrstSipNetMask.setDescription("This object indicates the IP subnet configured for the SIP voice register pool. The type of IP subnet used here is indicated by the csrstSipVoRegPoolIpAddrType object. ")
_CsrstSipProxySrvIpAddr_Type = InetAddress
_CsrstSipProxySrvIpAddr_Object = MibTableColumn
csrstSipProxySrvIpAddr = _CsrstSipProxySrvIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 4, 5, 1, 5),
    _CsrstSipProxySrvIpAddr_Type()
)
csrstSipProxySrvIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstSipProxySrvIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    csrstSipProxySrvIpAddr.setDescription("This object indicates the IP address of the proxy server configured for the SIP voice register pool. The type of IP address used here is indicated by the csrstSipVoRegPoolIpAddrType object. ")


class _CsrstSipProxySrvPref_Type(Unsigned32):
    """Custom type csrstSipProxySrvPref based on Unsigned32"""
    defaultValue = 0


_CsrstSipProxySrvPref_Type.__name__ = "Unsigned32"
_CsrstSipProxySrvPref_Object = MibTableColumn
csrstSipProxySrvPref = _CsrstSipProxySrvPref_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 4, 5, 1, 6),
    _CsrstSipProxySrvPref_Type()
)
csrstSipProxySrvPref.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstSipProxySrvPref.setStatus("current")
if mibBuilder.loadTexts:
    csrstSipProxySrvPref.setDescription("This object indicates the preference order for creating the VoIP dial peers in the voice register pool. Setting the preference enables the desired dial peer to be selected when multiple dial peers within a hunt group are matched for a dial string. A value of 0 has the highest preference. ")


class _CsrstSipProxySrvMonitor_Type(Integer32):
    """Custom type csrstSipProxySrvMonitor based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("icmp", 1),
          ("rtr", 2))
    )


_CsrstSipProxySrvMonitor_Type.__name__ = "Integer32"
_CsrstSipProxySrvMonitor_Object = MibTableColumn
csrstSipProxySrvMonitor = _CsrstSipProxySrvMonitor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 4, 5, 1, 7),
    _CsrstSipProxySrvMonitor_Type()
)
csrstSipProxySrvMonitor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstSipProxySrvMonitor.setStatus("current")
if mibBuilder.loadTexts:
    csrstSipProxySrvMonitor.setDescription("Cisco SIP SRST monitoring protocol of the proxy server configured for the SIP voice register pool. This monitoring protocol can be ICMP ping or RTR probes. ")
_CsrstSipProxySrvAltIpAddr_Type = InetAddress
_CsrstSipProxySrvAltIpAddr_Object = MibTableColumn
csrstSipProxySrvAltIpAddr = _CsrstSipProxySrvAltIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 4, 5, 1, 8),
    _CsrstSipProxySrvAltIpAddr_Type()
)
csrstSipProxySrvAltIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstSipProxySrvAltIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    csrstSipProxySrvAltIpAddr.setDescription("Cisco SIP SRST monitoring of an alternate IP address other than the proxy configured for the SIP voice register pool. The type of IP address used here is indicated by the csrstSipVoRegPoolIpAddrType object. ")


class _CsrstSipDefaultPreference_Type(Unsigned32):
    """Custom type csrstSipDefaultPreference based on Unsigned32"""
    defaultValue = 0


_CsrstSipDefaultPreference_Type.__name__ = "Unsigned32"
_CsrstSipDefaultPreference_Object = MibTableColumn
csrstSipDefaultPreference = _CsrstSipDefaultPreference_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 4, 5, 1, 9),
    _CsrstSipDefaultPreference_Type()
)
csrstSipDefaultPreference.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstSipDefaultPreference.setStatus("current")
if mibBuilder.loadTexts:
    csrstSipDefaultPreference.setDescription("This object indicates the default preference of the proxy dial-peers created in the voice register pool. If csrstSipProxySrvPref object is not set, the default preference is applied to the dial-peers created. A value of 0 has the highest preference. ")


class _CsrstSipVoRegPoolAppl_Type(SnmpAdminString):
    """Custom type csrstSipVoRegPoolAppl based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CsrstSipVoRegPoolAppl_Type.__name__ = "SnmpAdminString"
_CsrstSipVoRegPoolAppl_Object = MibTableColumn
csrstSipVoRegPoolAppl = _CsrstSipVoRegPoolAppl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 4, 5, 1, 10),
    _CsrstSipVoRegPoolAppl_Type()
)
csrstSipVoRegPoolAppl.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstSipVoRegPoolAppl.setStatus("current")
if mibBuilder.loadTexts:
    csrstSipVoRegPoolAppl.setDescription("Application for the SIP dial-peers configured under voice register pool. ")
_CsrstSipVoRegNumberListTable_Object = MibTable
csrstSipVoRegNumberListTable = _CsrstSipVoRegNumberListTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 4, 6)
)
if mibBuilder.loadTexts:
    csrstSipVoRegNumberListTable.setStatus("current")
if mibBuilder.loadTexts:
    csrstSipVoRegNumberListTable.setDescription("This table contains information about the configured number list for the corresponding voice register pool on this SIP SRST router. ")
_CsrstSipVoRegNumberListEntry_Object = MibTableRow
csrstSipVoRegNumberListEntry = _CsrstSipVoRegNumberListEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 4, 6, 1)
)
csrstSipVoRegNumberListEntry.setIndexNames(
    (0, "CISCO-SRST-MIB", "csrstSipVoRegPoolTag"),
    (0, "CISCO-SRST-MIB", "csrstSipVoRegNumberListIndex"),
)
if mibBuilder.loadTexts:
    csrstSipVoRegNumberListEntry.setStatus("current")
if mibBuilder.loadTexts:
    csrstSipVoRegNumberListEntry.setDescription("Information about a configured number list for the corresponding voice register pool. There is an entry in this table for each number list configured on this device. ")
_CsrstSipVoRegNumberListIndex_Type = Unsigned32
_CsrstSipVoRegNumberListIndex_Object = MibTableColumn
csrstSipVoRegNumberListIndex = _CsrstSipVoRegNumberListIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 4, 6, 1, 1),
    _CsrstSipVoRegNumberListIndex_Type()
)
csrstSipVoRegNumberListIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csrstSipVoRegNumberListIndex.setStatus("current")
if mibBuilder.loadTexts:
    csrstSipVoRegNumberListIndex.setDescription("A unique sequence number that indicates a number list configured for the corresponding voice register pool on this SRST router. ")
_CsrstSipVoRegNumberListTag_Type = Unsigned32
_CsrstSipVoRegNumberListTag_Object = MibTableColumn
csrstSipVoRegNumberListTag = _CsrstSipVoRegNumberListTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 4, 6, 1, 2),
    _CsrstSipVoRegNumberListTag_Type()
)
csrstSipVoRegNumberListTag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstSipVoRegNumberListTag.setStatus("current")
if mibBuilder.loadTexts:
    csrstSipVoRegNumberListTag.setDescription("This object indicates the particular index of the number list configured for the corresponding voice register pool. ")


class _CsrstSipVoRegNumberPattern_Type(CvE164Address):
    """Custom type csrstSipVoRegNumberPattern based on CvE164Address"""
    subtypeSpec = CvE164Address.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CsrstSipVoRegNumberPattern_Type.__name__ = "CvE164Address"
_CsrstSipVoRegNumberPattern_Object = MibTableColumn
csrstSipVoRegNumberPattern = _CsrstSipVoRegNumberPattern_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 4, 6, 1, 3),
    _CsrstSipVoRegNumberPattern_Type()
)
csrstSipVoRegNumberPattern.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstSipVoRegNumberPattern.setStatus("current")
if mibBuilder.loadTexts:
    csrstSipVoRegNumberPattern.setReference("ITU-T E.164, Q.931 chapter 4.5.10")
if mibBuilder.loadTexts:
    csrstSipVoRegNumberPattern.setDescription("This object indicates the number pattern that the registrar permits to handle the register message from the SIP phone. This number pattern is a fully qualified E.164 number.")


class _CsrstSipVoRegNumberPref_Type(Unsigned32):
    """Custom type csrstSipVoRegNumberPref based on Unsigned32"""
    defaultValue = 0


_CsrstSipVoRegNumberPref_Type.__name__ = "Unsigned32"
_CsrstSipVoRegNumberPref_Object = MibTableColumn
csrstSipVoRegNumberPref = _CsrstSipVoRegNumberPref_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 4, 6, 1, 4),
    _CsrstSipVoRegNumberPref_Type()
)
csrstSipVoRegNumberPref.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstSipVoRegNumberPref.setStatus("current")
if mibBuilder.loadTexts:
    csrstSipVoRegNumberPref.setDescription("This object indicates the preference of the number pattern configured for the corresponding voice register pool. ")
_CsrstSipVoRegNumberHuntstopEnabled_Type = TruthValue
_CsrstSipVoRegNumberHuntstopEnabled_Object = MibTableColumn
csrstSipVoRegNumberHuntstopEnabled = _CsrstSipVoRegNumberHuntstopEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 4, 6, 1, 5),
    _CsrstSipVoRegNumberHuntstopEnabled_Type()
)
csrstSipVoRegNumberHuntstopEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstSipVoRegNumberHuntstopEnabled.setStatus("current")
if mibBuilder.loadTexts:
    csrstSipVoRegNumberHuntstopEnabled.setDescription("This object indicates huntstop is enabled (true) or disabled (false) for the number pattern configured for the corresponding voice register pool. If enabled, the incoming call will stop hunting if the dial-peer is busy. If disabled, the incoming call will hunt further for dial-peers. ")
_CsrstSipEndpointTable_Object = MibTable
csrstSipEndpointTable = _CsrstSipEndpointTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 4, 7)
)
if mibBuilder.loadTexts:
    csrstSipEndpointTable.setStatus("current")
if mibBuilder.loadTexts:
    csrstSipEndpointTable.setDescription("This table contains general information about the configured SIP dial-peers (endpoints) on this SIP SRST router. ")
_CsrstSipEndpointEntry_Object = MibTableRow
csrstSipEndpointEntry = _CsrstSipEndpointEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 4, 7, 1)
)
csrstSipEndpointEntry.setIndexNames(
    (0, "CISCO-SRST-MIB", "csrstSipEndpointTag"),
)
if mibBuilder.loadTexts:
    csrstSipEndpointEntry.setStatus("current")
if mibBuilder.loadTexts:
    csrstSipEndpointEntry.setDescription("Information about a created SIP endpoint. There is an entry in this table for each SIP endpoint (dial-peer) configured on this device.")
_CsrstSipEndpointTag_Type = Unsigned32
_CsrstSipEndpointTag_Object = MibTableColumn
csrstSipEndpointTag = _CsrstSipEndpointTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 4, 7, 1, 1),
    _CsrstSipEndpointTag_Type()
)
csrstSipEndpointTag.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csrstSipEndpointTag.setStatus("current")
if mibBuilder.loadTexts:
    csrstSipEndpointTag.setDescription("A unique sequence number that indicates a SIP endpoint configured on this SRST router. ")
_CsrstSipVoRegPoolEdptTag_Type = Unsigned32
_CsrstSipVoRegPoolEdptTag_Object = MibTableColumn
csrstSipVoRegPoolEdptTag = _CsrstSipVoRegPoolEdptTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 4, 7, 1, 2),
    _CsrstSipVoRegPoolEdptTag_Type()
)
csrstSipVoRegPoolEdptTag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstSipVoRegPoolEdptTag.setStatus("current")
if mibBuilder.loadTexts:
    csrstSipVoRegPoolEdptTag.setDescription("This object indicates the voice register pool tag from which the corresponding SIP endpoint (dial-peer) is created. ")
_CsrstSipEndpointIpAddrType_Type = InetAddressType
_CsrstSipEndpointIpAddrType_Object = MibTableColumn
csrstSipEndpointIpAddrType = _CsrstSipEndpointIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 4, 7, 1, 3),
    _CsrstSipEndpointIpAddrType_Type()
)
csrstSipEndpointIpAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstSipEndpointIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    csrstSipEndpointIpAddrType.setDescription("Internet address type governing the address type format for one or more InetAddress objects in this MIB. The associated InetAddress objects' description will refer back to this type object as appropriate. ")
_CsrstSipEndpointIpAddress_Type = InetAddress
_CsrstSipEndpointIpAddress_Object = MibTableColumn
csrstSipEndpointIpAddress = _CsrstSipEndpointIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 4, 7, 1, 4),
    _CsrstSipEndpointIpAddress_Type()
)
csrstSipEndpointIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstSipEndpointIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    csrstSipEndpointIpAddress.setDescription("This object indicates the SIP endpoint IP address configured on this router. The type of IP address used here is indicated by the csrstSipEndpointIpAddrType object. ")


class _CsrstSipEndpointDN_Type(CvE164Address):
    """Custom type csrstSipEndpointDN based on CvE164Address"""
    subtypeSpec = CvE164Address.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CsrstSipEndpointDN_Type.__name__ = "CvE164Address"
_CsrstSipEndpointDN_Object = MibTableColumn
csrstSipEndpointDN = _CsrstSipEndpointDN_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 1, 4, 7, 1, 5),
    _CsrstSipEndpointDN_Type()
)
csrstSipEndpointDN.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrstSipEndpointDN.setStatus("current")
if mibBuilder.loadTexts:
    csrstSipEndpointDN.setDescription("This object indicates the SIP phone's DN or line number assigned to the SIP endpoint. ")
_CiscoSrstMIBConformance_ObjectIdentity = ObjectIdentity
ciscoSrstMIBConformance = _CiscoSrstMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 2)
)
_CiscoSrstMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoSrstMIBCompliances = _CiscoSrstMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 2, 1)
)
_CiscoSrstMIBGroups_ObjectIdentity = ObjectIdentity
ciscoSrstMIBGroups = _CiscoSrstMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 2, 2)
)


class _CsrstSysNotifSeverity_Type(Integer32):
    """Custom type csrstSysNotifSeverity based on Integer32"""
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


_CsrstSysNotifSeverity_Type.__name__ = "Integer32"
_CsrstSysNotifSeverity_Object = MibScalar
csrstSysNotifSeverity = _CsrstSysNotifSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 2, 2, 2, 1),
    _CsrstSysNotifSeverity_Type()
)
csrstSysNotifSeverity.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    csrstSysNotifSeverity.setStatus("current")
if mibBuilder.loadTexts:
    csrstSysNotifSeverity.setDescription("The internally-defined severity of the particular alarm condition, associated with the most recent SNMP notification. A subsequent event in which the alarm condition changes from its failed state back to a 'normal' state has a severity of 'clear'. This severity-level value is supplied with each SRST specific notification. ")


class _CsrstSysNotifReason_Type(SnmpAdminString):
    """Custom type csrstSysNotifReason based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CsrstSysNotifReason_Type.__name__ = "SnmpAdminString"
_CsrstSysNotifReason_Object = MibScalar
csrstSysNotifReason = _CsrstSysNotifReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 2, 2, 2, 2),
    _CsrstSysNotifReason_Type()
)
csrstSysNotifReason.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    csrstSysNotifReason.setStatus("current")
if mibBuilder.loadTexts:
    csrstSysNotifReason.setDescription("The internally-defined failure cause of the particular alarm condition, associated with the most recent system notification. ")

# Managed Objects groups

csrstConfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 2, 2, 1)
)
csrstConfGroup.setObjects(
      *(("CISCO-SRST-MIB", "csrstEnabled"),
        ("CISCO-SRST-MIB", "csrstVersion"),
        ("CISCO-SRST-MIB", "csrstIPAddressType"),
        ("CISCO-SRST-MIB", "csrstIPAddress"),
        ("CISCO-SRST-MIB", "csrstPortNumber"),
        ("CISCO-SRST-MIB", "csrstMaxConferences"),
        ("CISCO-SRST-MIB", "csrstMaxEphones"),
        ("CISCO-SRST-MIB", "csrstMaxDN"),
        ("CISCO-SRST-MIB", "csrstSipPhoneUnRegThreshold"),
        ("CISCO-SRST-MIB", "csrstCallFwdNoAnswer"),
        ("CISCO-SRST-MIB", "csrstCallFwdNoAnswerTo"),
        ("CISCO-SRST-MIB", "csrstCallFwdBusy"),
        ("CISCO-SRST-MIB", "csrstMohFilename"),
        ("CISCO-SRST-MIB", "csrstMohMulticastAddrType"),
        ("CISCO-SRST-MIB", "csrstMohMulticastAddr"),
        ("CISCO-SRST-MIB", "csrstMohMulticastPort"),
        ("CISCO-SRST-MIB", "csrstVoiceMailNumber"),
        ("CISCO-SRST-MIB", "csrstSystemMessagePrimary"),
        ("CISCO-SRST-MIB", "csrstSystemMessageSecondary"),
        ("CISCO-SRST-MIB", "csrstScriptName"),
        ("CISCO-SRST-MIB", "csrstSecondaryDialTone"),
        ("CISCO-SRST-MIB", "csrstTransferSystem"),
        ("CISCO-SRST-MIB", "csrstUserLocaleInfo"),
        ("CISCO-SRST-MIB", "csrstDateFormat"),
        ("CISCO-SRST-MIB", "csrstTimeFormat"),
        ("CISCO-SRST-MIB", "csrstInterdigitTo"),
        ("CISCO-SRST-MIB", "csrstBusyTo"),
        ("CISCO-SRST-MIB", "csrstAlertTo"),
        ("CISCO-SRST-MIB", "csrstXlateCalledNumber"),
        ("CISCO-SRST-MIB", "csrstXlateCallingNumber"),
        ("CISCO-SRST-MIB", "csrstAliasTag"),
        ("CISCO-SRST-MIB", "csrstAliasNumPattern"),
        ("CISCO-SRST-MIB", "csrstAliasAltNumber"),
        ("CISCO-SRST-MIB", "csrstAliasPreference"),
        ("CISCO-SRST-MIB", "csrstAliasHuntStopEnabled"),
        ("CISCO-SRST-MIB", "csrstAccessCodeType"),
        ("CISCO-SRST-MIB", "csrstAccessCode"),
        ("CISCO-SRST-MIB", "csrstAccessCodeDIDEnabled"),
        ("CISCO-SRST-MIB", "csrstLimitDNType"),
        ("CISCO-SRST-MIB", "csrstLimitDN"),
        ("CISCO-SRST-MIB", "csrstNotificationEnabled"))
)
if mibBuilder.loadTexts:
    csrstConfGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    csrstConfGroup.setDescription("A collection of objects which are used to show the current running configuration of Cisco SRST feature. ")

csrstNotifInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 2, 2, 2)
)
csrstNotifInfoGroup.setObjects(
      *(("CISCO-SRST-MIB", "csrstSysNotifSeverity"),
        ("CISCO-SRST-MIB", "csrstSysNotifReason"))
)
if mibBuilder.loadTexts:
    csrstNotifInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    csrstNotifInfoGroup.setDescription("A collection of objects which are used to show the severity and reason of a notifi- cation. ")

csrstActiveStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 2, 2, 3)
)
csrstActiveStatsGroup.setObjects(
      *(("CISCO-SRST-MIB", "csrstState"),
        ("CISCO-SRST-MIB", "csrstSipPhoneCurrentRegistered"),
        ("CISCO-SRST-MIB", "csrstSipCallLegs"),
        ("CISCO-SRST-MIB", "csrstTotalUpTime"))
)
if mibBuilder.loadTexts:
    csrstActiveStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    csrstActiveStatsGroup.setDescription("A collection of objects which are used to show the activity status of Cisco SRST or SIP SRST feature. ")

csrstSipConfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 2, 2, 4)
)
csrstSipConfGroup.setObjects(
      *(("CISCO-SRST-MIB", "csrstSipRegSrvExpMax"),
        ("CISCO-SRST-MIB", "csrstSipRegSrvExpMin"),
        ("CISCO-SRST-MIB", "csrstSipIp2IpGlobalEnabled"),
        ("CISCO-SRST-MIB", "csrstSipSend300MultSupport"),
        ("CISCO-SRST-MIB", "csrstSipNetId"),
        ("CISCO-SRST-MIB", "csrstSipVoRegPoolIpAddrType"),
        ("CISCO-SRST-MIB", "csrstSipNetMask"),
        ("CISCO-SRST-MIB", "csrstSipProxySrvIpAddr"),
        ("CISCO-SRST-MIB", "csrstSipProxySrvPref"),
        ("CISCO-SRST-MIB", "csrstSipProxySrvMonitor"),
        ("CISCO-SRST-MIB", "csrstSipProxySrvAltIpAddr"),
        ("CISCO-SRST-MIB", "csrstSipDefaultPreference"),
        ("CISCO-SRST-MIB", "csrstSipVoRegPoolAppl"),
        ("CISCO-SRST-MIB", "csrstSipVoRegNumberListTag"),
        ("CISCO-SRST-MIB", "csrstSipVoRegNumberPattern"),
        ("CISCO-SRST-MIB", "csrstSipVoRegNumberPref"),
        ("CISCO-SRST-MIB", "csrstSipVoRegNumberHuntstopEnabled"),
        ("CISCO-SRST-MIB", "csrstSipVoRegPoolEdptTag"),
        ("CISCO-SRST-MIB", "csrstSipEndpointIpAddrType"),
        ("CISCO-SRST-MIB", "csrstSipEndpointIpAddress"),
        ("CISCO-SRST-MIB", "csrstSipEndpointDN"))
)
if mibBuilder.loadTexts:
    csrstSipConfGroup.setStatus("current")
if mibBuilder.loadTexts:
    csrstSipConfGroup.setDescription("A collection of objects which are used to show the current running configuration of Cisco SIP SRST feature. ")

csrstConfGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 2, 2, 6)
)
csrstConfGroupRev1.setObjects(
      *(("CISCO-SRST-MIB", "csrstEnabled"),
        ("CISCO-SRST-MIB", "csrstVersion"),
        ("CISCO-SRST-MIB", "csrstIPAddressType"),
        ("CISCO-SRST-MIB", "csrstIPAddress"),
        ("CISCO-SRST-MIB", "csrstPortNumber"),
        ("CISCO-SRST-MIB", "csrstMaxConferences"),
        ("CISCO-SRST-MIB", "csrstMaxEphones"),
        ("CISCO-SRST-MIB", "csrstMaxDN"),
        ("CISCO-SRST-MIB", "csrstSipPhoneUnRegThreshold"),
        ("CISCO-SRST-MIB", "csrstCallFwdNoAnswer"),
        ("CISCO-SRST-MIB", "csrstCallFwdNoAnswerTo"),
        ("CISCO-SRST-MIB", "csrstCallFwdBusy"),
        ("CISCO-SRST-MIB", "csrstMohFilename"),
        ("CISCO-SRST-MIB", "csrstMohMulticastAddrType"),
        ("CISCO-SRST-MIB", "csrstMohMulticastAddr"),
        ("CISCO-SRST-MIB", "csrstMohMulticastPort"),
        ("CISCO-SRST-MIB", "csrstVoiceMailNumber"),
        ("CISCO-SRST-MIB", "csrstSystemMessagePrimary"),
        ("CISCO-SRST-MIB", "csrstSystemMessageSecondary"),
        ("CISCO-SRST-MIB", "csrstScriptName"),
        ("CISCO-SRST-MIB", "csrstSecondaryDialTone"),
        ("CISCO-SRST-MIB", "csrstTransferSystem"),
        ("CISCO-SRST-MIB", "csrstDateFormat"),
        ("CISCO-SRST-MIB", "csrstTimeFormat"),
        ("CISCO-SRST-MIB", "csrstInterdigitTo"),
        ("CISCO-SRST-MIB", "csrstBusyTo"),
        ("CISCO-SRST-MIB", "csrstAlertTo"),
        ("CISCO-SRST-MIB", "csrstXlateCalledNumber"),
        ("CISCO-SRST-MIB", "csrstXlateCallingNumber"),
        ("CISCO-SRST-MIB", "csrstAliasTag"),
        ("CISCO-SRST-MIB", "csrstAliasNumPattern"),
        ("CISCO-SRST-MIB", "csrstAliasAltNumber"),
        ("CISCO-SRST-MIB", "csrstAliasPreference"),
        ("CISCO-SRST-MIB", "csrstAliasHuntStopEnabled"),
        ("CISCO-SRST-MIB", "csrstAccessCodeType"),
        ("CISCO-SRST-MIB", "csrstAccessCode"),
        ("CISCO-SRST-MIB", "csrstAccessCodeDIDEnabled"),
        ("CISCO-SRST-MIB", "csrstLimitDNType"),
        ("CISCO-SRST-MIB", "csrstLimitDN"),
        ("CISCO-SRST-MIB", "csrstNotificationEnabled"),
        ("CISCO-SRST-MIB", "csrstUserLocaleInfoRev1"))
)
if mibBuilder.loadTexts:
    csrstConfGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    csrstConfGroupRev1.setDescription("A collection of objects which are used to show the current running configuration of Cisco SRST feature. ")


# Notification objects

csrstStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 0, 1)
)
csrstStateChange.setObjects(
      *(("CISCO-SRST-MIB", "csrstSysNotifSeverity"),
        ("CISCO-SRST-MIB", "csrstState"),
        ("CISCO-SRST-MIB", "csrstSysNotifReason"))
)
if mibBuilder.loadTexts:
    csrstStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    csrstStateChange.setDescription("An SRST up or down state change notification is generated. This indicates one or more phones is registered to the SRST router or none is registered. ")

csrstFailNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 0, 2)
)
csrstFailNotif.setObjects(
      *(("CISCO-SRST-MIB", "csrstSysNotifSeverity"),
        ("CISCO-SRST-MIB", "csrstSysNotifReason"))
)
if mibBuilder.loadTexts:
    csrstFailNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    csrstFailNotif.setDescription("A failure notification is generated when the SRST router encounters a catastrophic failure. ")

csrstSipPhoneUnRegThresholdExceed = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 0, 3)
)
csrstSipPhoneUnRegThresholdExceed.setObjects(
      *(("CISCO-SRST-MIB", "csrstSipPhoneUnRegThreshold"),
        ("CISCO-SRST-MIB", "csrstSipPhoneCurrentRegistered"))
)
if mibBuilder.loadTexts:
    csrstSipPhoneUnRegThresholdExceed.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    csrstSipPhoneUnRegThresholdExceed.setDescription("A SIP phone unregistration notification is generated when the number of SIP phone unregistrations have exceeded the threshold. The number of currently registered SIP phones is provided here by csrstSipPhoneCurrentRegistered object as a reference such that if csrstSipPhoneCurrentRegistered falls below csrstSipPhoneUnRegThreshold, a notification will be generated to indicate that the number of unregistered SIP phones has crossed the threshold. ")

csrstSipPhoneRegFailed = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 0, 4)
)
csrstSipPhoneRegFailed.setObjects(
    ("CISCO-SRST-MIB", "csrstSipEndpointIpAddress")
)
if mibBuilder.loadTexts:
    csrstSipPhoneRegFailed.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    csrstSipPhoneRegFailed.setDescription("A SIP phone fail registration notification is generated when the SIP phone fails to register. ")

csrstConferenceFailed = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 0, 5)
)
csrstConferenceFailed.setObjects(
    ("CISCO-SRST-MIB", "csrstMaxConferences")
)
if mibBuilder.loadTexts:
    csrstConferenceFailed.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    csrstConferenceFailed.setDescription("A conference failure notification is generated when the maximum number of conferences are exceeded. ")


# Notifications groups

csrstMIBNotifsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 2, 2, 5)
)
csrstMIBNotifsGroup.setObjects(
      *(("CISCO-SRST-MIB", "csrstStateChange"),
        ("CISCO-SRST-MIB", "csrstFailNotif"),
        ("CISCO-SRST-MIB", "csrstSipPhoneUnRegThresholdExceed"),
        ("CISCO-SRST-MIB", "csrstSipPhoneRegFailed"),
        ("CISCO-SRST-MIB", "csrstConferenceFailed"))
)
if mibBuilder.loadTexts:
    csrstMIBNotifsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    csrstMIBNotifsGroup.setDescription("A collection of notifications for Cisco SRST or SIP SRST feature. ")


# Agent capabilities


# Module compliance

ciscoSrstMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 2, 1, 1)
)
ciscoSrstMIBCompliance.setObjects(
      *(("CISCO-SRST-MIB", "csrstConfGroup"),
        ("CISCO-SRST-MIB", "csrstNotifInfoGroup"),
        ("CISCO-SRST-MIB", "csrstSipConfGroup"),
        ("CISCO-SRST-MIB", "csrstActiveStatsGroup"),
        ("CISCO-SRST-MIB", "csrstMIBNotifsGroup"))
)
if mibBuilder.loadTexts:
    ciscoSrstMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSrstMIBCompliance.setDescription("The compliance statement for the Cisco Survivable Remote Site Telephony (SRST) MIB. ")

ciscoSrstMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 441, 2, 1, 2)
)
ciscoSrstMIBComplianceRev1.setObjects(
      *(("CISCO-SRST-MIB", "csrstNotifInfoGroup"),
        ("CISCO-SRST-MIB", "csrstSipConfGroup"),
        ("CISCO-SRST-MIB", "csrstActiveStatsGroup"),
        ("CISCO-SRST-MIB", "csrstMIBNotifsGroup"),
        ("CISCO-SRST-MIB", "csrstConfGroupRev1"))
)
if mibBuilder.loadTexts:
    ciscoSrstMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSrstMIBComplianceRev1.setDescription("The compliance statement for the Cisco Survivable Remote Site Telephony (SRST) MIB. ")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SRST-MIB",
    **{"SrstOperType": SrstOperType,
       "ciscoSrstMIB": ciscoSrstMIB,
       "ciscoSrstMIBNotifications": ciscoSrstMIBNotifications,
       "csrstStateChange": csrstStateChange,
       "csrstFailNotif": csrstFailNotif,
       "csrstSipPhoneUnRegThresholdExceed": csrstSipPhoneUnRegThresholdExceed,
       "csrstSipPhoneRegFailed": csrstSipPhoneRegFailed,
       "csrstConferenceFailed": csrstConferenceFailed,
       "ciscoSrstMIBObjects": ciscoSrstMIBObjects,
       "csrstGlobal": csrstGlobal,
       "csrstConf": csrstConf,
       "csrstEnabled": csrstEnabled,
       "csrstVersion": csrstVersion,
       "csrstIPAddressType": csrstIPAddressType,
       "csrstIPAddress": csrstIPAddress,
       "csrstPortNumber": csrstPortNumber,
       "csrstMaxConferences": csrstMaxConferences,
       "csrstMaxEphones": csrstMaxEphones,
       "csrstMaxDN": csrstMaxDN,
       "csrstSipPhoneUnRegThreshold": csrstSipPhoneUnRegThreshold,
       "csrstCallFwdNoAnswer": csrstCallFwdNoAnswer,
       "csrstCallFwdNoAnswerTo": csrstCallFwdNoAnswerTo,
       "csrstCallFwdBusy": csrstCallFwdBusy,
       "csrstMohFilename": csrstMohFilename,
       "csrstMohMulticastAddrType": csrstMohMulticastAddrType,
       "csrstMohMulticastAddr": csrstMohMulticastAddr,
       "csrstMohMulticastPort": csrstMohMulticastPort,
       "csrstVoiceMailNumber": csrstVoiceMailNumber,
       "csrstSystemMessagePrimary": csrstSystemMessagePrimary,
       "csrstSystemMessageSecondary": csrstSystemMessageSecondary,
       "csrstScriptName": csrstScriptName,
       "csrstSecondaryDialTone": csrstSecondaryDialTone,
       "csrstTransferSystem": csrstTransferSystem,
       "csrstUserLocaleInfo": csrstUserLocaleInfo,
       "csrstDateFormat": csrstDateFormat,
       "csrstTimeFormat": csrstTimeFormat,
       "csrstInterdigitTo": csrstInterdigitTo,
       "csrstBusyTo": csrstBusyTo,
       "csrstAlertTo": csrstAlertTo,
       "csrstXlateCalledNumber": csrstXlateCalledNumber,
       "csrstXlateCallingNumber": csrstXlateCallingNumber,
       "csrstAliasTable": csrstAliasTable,
       "csrstAliasEntry": csrstAliasEntry,
       "csrstAliasIndex": csrstAliasIndex,
       "csrstAliasTag": csrstAliasTag,
       "csrstAliasNumPattern": csrstAliasNumPattern,
       "csrstAliasAltNumber": csrstAliasAltNumber,
       "csrstAliasPreference": csrstAliasPreference,
       "csrstAliasHuntStopEnabled": csrstAliasHuntStopEnabled,
       "csrstAccessCodeTable": csrstAccessCodeTable,
       "csrstAccessCodeEntry": csrstAccessCodeEntry,
       "csrstAccessCodeType": csrstAccessCodeType,
       "csrstAccessCode": csrstAccessCode,
       "csrstAccessCodeDIDEnabled": csrstAccessCodeDIDEnabled,
       "csrstLimitDNTable": csrstLimitDNTable,
       "csrstLimitDNEntry": csrstLimitDNEntry,
       "csrstLimitDNType": csrstLimitDNType,
       "csrstLimitDN": csrstLimitDN,
       "csrstNotificationEnabled": csrstNotificationEnabled,
       "csrstUserLocaleInfoRev1": csrstUserLocaleInfoRev1,
       "csrstActiveStats": csrstActiveStats,
       "csrstState": csrstState,
       "csrstSipPhoneCurrentRegistered": csrstSipPhoneCurrentRegistered,
       "csrstSipCallLegs": csrstSipCallLegs,
       "csrstTotalUpTime": csrstTotalUpTime,
       "csrstSipConf": csrstSipConf,
       "csrstSipRegSrvExpMax": csrstSipRegSrvExpMax,
       "csrstSipRegSrvExpMin": csrstSipRegSrvExpMin,
       "csrstSipIp2IpGlobalEnabled": csrstSipIp2IpGlobalEnabled,
       "csrstSipSend300MultSupport": csrstSipSend300MultSupport,
       "csrstSipVoRegPoolTable": csrstSipVoRegPoolTable,
       "csrstSipVoRegPoolEntry": csrstSipVoRegPoolEntry,
       "csrstSipVoRegPoolTag": csrstSipVoRegPoolTag,
       "csrstSipNetId": csrstSipNetId,
       "csrstSipVoRegPoolIpAddrType": csrstSipVoRegPoolIpAddrType,
       "csrstSipNetMask": csrstSipNetMask,
       "csrstSipProxySrvIpAddr": csrstSipProxySrvIpAddr,
       "csrstSipProxySrvPref": csrstSipProxySrvPref,
       "csrstSipProxySrvMonitor": csrstSipProxySrvMonitor,
       "csrstSipProxySrvAltIpAddr": csrstSipProxySrvAltIpAddr,
       "csrstSipDefaultPreference": csrstSipDefaultPreference,
       "csrstSipVoRegPoolAppl": csrstSipVoRegPoolAppl,
       "csrstSipVoRegNumberListTable": csrstSipVoRegNumberListTable,
       "csrstSipVoRegNumberListEntry": csrstSipVoRegNumberListEntry,
       "csrstSipVoRegNumberListIndex": csrstSipVoRegNumberListIndex,
       "csrstSipVoRegNumberListTag": csrstSipVoRegNumberListTag,
       "csrstSipVoRegNumberPattern": csrstSipVoRegNumberPattern,
       "csrstSipVoRegNumberPref": csrstSipVoRegNumberPref,
       "csrstSipVoRegNumberHuntstopEnabled": csrstSipVoRegNumberHuntstopEnabled,
       "csrstSipEndpointTable": csrstSipEndpointTable,
       "csrstSipEndpointEntry": csrstSipEndpointEntry,
       "csrstSipEndpointTag": csrstSipEndpointTag,
       "csrstSipVoRegPoolEdptTag": csrstSipVoRegPoolEdptTag,
       "csrstSipEndpointIpAddrType": csrstSipEndpointIpAddrType,
       "csrstSipEndpointIpAddress": csrstSipEndpointIpAddress,
       "csrstSipEndpointDN": csrstSipEndpointDN,
       "ciscoSrstMIBConformance": ciscoSrstMIBConformance,
       "ciscoSrstMIBCompliances": ciscoSrstMIBCompliances,
       "ciscoSrstMIBCompliance": ciscoSrstMIBCompliance,
       "ciscoSrstMIBComplianceRev1": ciscoSrstMIBComplianceRev1,
       "ciscoSrstMIBGroups": ciscoSrstMIBGroups,
       "csrstConfGroup": csrstConfGroup,
       "csrstNotifInfoGroup": csrstNotifInfoGroup,
       "csrstSysNotifSeverity": csrstSysNotifSeverity,
       "csrstSysNotifReason": csrstSysNotifReason,
       "csrstActiveStatsGroup": csrstActiveStatsGroup,
       "csrstSipConfGroup": csrstSipConfGroup,
       "csrstMIBNotifsGroup": csrstMIBNotifsGroup,
       "csrstConfGroupRev1": csrstConfGroupRev1}
)
