# SNMP MIB module (CISCO-VOICE-IF-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VOICE-IF-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:16:37 2026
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

(CountryCode,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CountryCode")

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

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

ciscoVoiceInterfaceMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 64)
)
if mibBuilder.loadTexts:
    ciscoVoiceInterfaceMIB.setRevisions(
        ("2003-07-18 00:00",
         "2001-03-08 00:00")
    )
if mibBuilder.loadTexts:
    ciscoVoiceInterfaceMIB.setLastUpdated("200307180000Z")
if mibBuilder.loadTexts:
    ciscoVoiceInterfaceMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVoiceInterfaceMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-voice@cisco.com")
if mibBuilder.loadTexts:
    ciscoVoiceInterfaceMIB.setDescription("Common Voice Interface MIB module. The MIB module manages the common voice related parameters for both voice analog and ISDN interfaces. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CvIfObjects_ObjectIdentity = ObjectIdentity
cvIfObjects = _CvIfObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 64, 1)
)
_CvIfCfgObjects_ObjectIdentity = ObjectIdentity
cvIfCfgObjects = _CvIfCfgObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 64, 1, 1)
)
_CvIfCfgTable_Object = MibTable
cvIfCfgTable = _CvIfCfgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 64, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cvIfCfgTable.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCfgTable.setDescription("The Voice Common Configuration Table. It contains information about the voice related configuration parameters for both analog and digital telephony interfaces. ")
_CvIfCfgEntry_Object = MibTableRow
cvIfCfgEntry = _CvIfCfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 64, 1, 1, 1, 1)
)
cvIfCfgEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cvIfCfgEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCfgEntry.setDescription("An entry in the configuration table for each voice analog interface or voice feature associated ISDN D channel. The entry is automatically created when a voice analog interface hardware is found or ISDN D channel is configured and the ISDN associated voice support hardware is detected by the managed system. For the ISDN D channel associated entry, the entry is deleted after ISDN D channel is removed. ")
_CvIfCfgNoiseRegEnable_Type = TruthValue
_CvIfCfgNoiseRegEnable_Object = MibTableColumn
cvIfCfgNoiseRegEnable = _CvIfCfgNoiseRegEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 64, 1, 1, 1, 1, 1),
    _CvIfCfgNoiseRegEnable_Type()
)
cvIfCfgNoiseRegEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvIfCfgNoiseRegEnable.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCfgNoiseRegEnable.setDescription("The object indicates whether or not the background noise should be played to fill silence gaps if VAD is activated. The default value of this object is enabled. ")
_CvIfCfgNonLinearProcEnable_Type = TruthValue
_CvIfCfgNonLinearProcEnable_Object = MibTableColumn
cvIfCfgNonLinearProcEnable = _CvIfCfgNonLinearProcEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 64, 1, 1, 1, 1, 2),
    _CvIfCfgNonLinearProcEnable_Type()
)
cvIfCfgNonLinearProcEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvIfCfgNonLinearProcEnable.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCfgNonLinearProcEnable.setDescription("The object indicates whether or not the Nonlinear Processing is enabled for the interface. The default value of this object is enabled. ")


class _CvIfCfgMusicOnHoldThreshold_Type(Integer32):
    """Custom type cvIfCfgMusicOnHoldThreshold based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-70, -30),
    )


_CvIfCfgMusicOnHoldThreshold_Type.__name__ = "Integer32"
_CvIfCfgMusicOnHoldThreshold_Object = MibTableColumn
cvIfCfgMusicOnHoldThreshold = _CvIfCfgMusicOnHoldThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 64, 1, 1, 1, 1, 3),
    _CvIfCfgMusicOnHoldThreshold_Type()
)
cvIfCfgMusicOnHoldThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvIfCfgMusicOnHoldThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCfgMusicOnHoldThreshold.setUnits("dBm")
if mibBuilder.loadTexts:
    cvIfCfgMusicOnHoldThreshold.setDescription("The object specifies the Music On Hold Threshold for the interface. The default value of this object is -38 dBm. ")


class _CvIfCfgInGain_Type(Integer32):
    """Custom type cvIfCfgInGain based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-6, 14),
    )


_CvIfCfgInGain_Type.__name__ = "Integer32"
_CvIfCfgInGain_Object = MibTableColumn
cvIfCfgInGain = _CvIfCfgInGain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 64, 1, 1, 1, 1, 4),
    _CvIfCfgInGain_Type()
)
cvIfCfgInGain.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvIfCfgInGain.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCfgInGain.setUnits("dB")
if mibBuilder.loadTexts:
    cvIfCfgInGain.setDescription("This object contains the amount of gain inserted at the receiver side of the interface. The input gain settings only define a gain/loss relative to the 0 dB setting. The absolute loss at the 0 dB setting could be implementation dependent based on the desired network loss plan. The default value of this object is 0 dB (decibel). ")


class _CvIfCfgOutAttn_Type(Integer32):
    """Custom type cvIfCfgOutAttn based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 14),
    )


_CvIfCfgOutAttn_Type.__name__ = "Integer32"
_CvIfCfgOutAttn_Object = MibTableColumn
cvIfCfgOutAttn = _CvIfCfgOutAttn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 64, 1, 1, 1, 1, 5),
    _CvIfCfgOutAttn_Type()
)
cvIfCfgOutAttn.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvIfCfgOutAttn.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCfgOutAttn.setUnits("dB")
if mibBuilder.loadTexts:
    cvIfCfgOutAttn.setDescription("This object contains the amount of attenuation inserted at the transmit side of the interface. The output attenuation settings only define a loss relative to the 0 dB setting. The absolute loss at the 0 dB setting could be implementation dependent based on the desired network loss plan. The default value of this object is 0 dB (decibel). ")
_CvIfCfgEchoCancelEnable_Type = TruthValue
_CvIfCfgEchoCancelEnable_Object = MibTableColumn
cvIfCfgEchoCancelEnable = _CvIfCfgEchoCancelEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 64, 1, 1, 1, 1, 6),
    _CvIfCfgEchoCancelEnable_Type()
)
cvIfCfgEchoCancelEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvIfCfgEchoCancelEnable.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCfgEchoCancelEnable.setDescription("The object specifies whether or not the Echo Cancellation is enabled for the interface. The default value of this object is enabled. ")


class _CvIfCfgEchoCancelCoverage_Type(Integer32):
    """Custom type cvIfCfgEchoCancelCoverage based on Integer32"""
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
              10)
        )
    )
    namedValues = NamedValues(
        *(("echoCanceller16ms", 1),
          ("echoCanceller24ms", 2),
          ("echoCanceller32ms", 3),
          ("echoCanceller8ms", 4),
          ("echoCanceller48ms", 5),
          ("echoCanceller64ms", 6),
          ("echoCanceller80ms", 7),
          ("echoCanceller96ms", 8),
          ("echoCanceller112ms", 9),
          ("echoCanceller128ms", 10))
    )


_CvIfCfgEchoCancelCoverage_Type.__name__ = "Integer32"
_CvIfCfgEchoCancelCoverage_Object = MibTableColumn
cvIfCfgEchoCancelCoverage = _CvIfCfgEchoCancelCoverage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 64, 1, 1, 1, 1, 7),
    _CvIfCfgEchoCancelCoverage_Type()
)
cvIfCfgEchoCancelCoverage.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvIfCfgEchoCancelCoverage.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCfgEchoCancelCoverage.setDescription("The object specifies the Echo Canceller coverage for the interface. This object is valid if the cvIfCfgEchoCancelEnable object is 'true'. echoCanceller8ms - 8 millisecs echo canceller coverage. echoCanceller16ms - 16 millisecs echo canceller coverage. echoCanceller24ms - 24 millisecs echo canceller coverage. echoCanceller32ms - 32 millisecs echo canceller coverage. echoCanceller48ms - 48 millisecs echo canceller coverage. echoCanceller64ms - 64 millisecs echo canceller coverage. echoCanceller80ms - 80 millisecs echo canceller coverage. echoCanceller96ms - 96 millisecs echo canceller coverage. echoCanceller112ms - 112 millisecs echo canceller coverage. echoCanceller128ms - 128 millisecs echo canceller coverage. The default value of this object is echoCanceller8ms or echoCanceller64ms, depending on the particular echo canceller. ")


class _CvIfCfgConnectionMode_Type(Integer32):
    """Custom type cvIfCfgConnectionMode based on Integer32"""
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
        *(("normal", 1),
          ("trunk", 2),
          ("plar", 3),
          ("tieline", 4))
    )


_CvIfCfgConnectionMode_Type.__name__ = "Integer32"
_CvIfCfgConnectionMode_Object = MibTableColumn
cvIfCfgConnectionMode = _CvIfCfgConnectionMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 64, 1, 1, 1, 1, 8),
    _CvIfCfgConnectionMode_Type()
)
cvIfCfgConnectionMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvIfCfgConnectionMode.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCfgConnectionMode.setDescription("The object indicates the connection mode of the interface. normal - the interface acts normally to handle incoming and outgoing call. trunk - the interface acts in trunking mode. trunking mode causes two interfaces (on either the same or different routers) to be always conferenced together, and for telephony signaling to be passed transparently through the VoIP system rather than trapped and interpreted by the session application on the router(s). plar - the interface acts in PLAR (private line automatic ringdown) mode. PLAR is handled by associating a peer directly with an interface such that when the interface goes off-hook, that peer is used to setup the second call leg and conference them together without the caller having to dial any digits. tieline- the interface acts in tie-line mode. This specifies a connection that emulates a temporary tie-line trunk to a PBX. A tie-line connection is automatically set up for each call and torn down when the call ends. ")


class _CvIfCfgConnectionNumber_Type(DisplayString):
    """Custom type cvIfCfgConnectionNumber based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CvIfCfgConnectionNumber_Type.__name__ = "DisplayString"
_CvIfCfgConnectionNumber_Object = MibTableColumn
cvIfCfgConnectionNumber = _CvIfCfgConnectionNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 64, 1, 1, 1, 1, 9),
    _CvIfCfgConnectionNumber_Type()
)
cvIfCfgConnectionNumber.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvIfCfgConnectionNumber.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCfgConnectionNumber.setDescription("This is the E.164 phone number that is used to establish connection with trunking mode or PLAR mode. If the cvIfCfgConnectionMode is 'normal', then this object will be a zero length string. ")


class _CvIfCfgInitialDigitTimeOut_Type(Integer32):
    """Custom type cvIfCfgInitialDigitTimeOut based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 120),
    )


_CvIfCfgInitialDigitTimeOut_Type.__name__ = "Integer32"
_CvIfCfgInitialDigitTimeOut_Object = MibTableColumn
cvIfCfgInitialDigitTimeOut = _CvIfCfgInitialDigitTimeOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 64, 1, 1, 1, 1, 10),
    _CvIfCfgInitialDigitTimeOut_Type()
)
cvIfCfgInitialDigitTimeOut.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvIfCfgInitialDigitTimeOut.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCfgInitialDigitTimeOut.setUnits("seconds")
if mibBuilder.loadTexts:
    cvIfCfgInitialDigitTimeOut.setDescription("This is the initial digit timeout that indicates the amount of time the managed system waits for an initial input digit from the caller. The timer is activated when the call is accepted and is deactivated upon digit input. If the timer expires, the caller is signaled through the appropriate tone and the call is abandoned. The value of zero disables the timer. The default value of this object is 10 seconds. ")


class _CvIfCfgInterDigitTimeOut_Type(Integer32):
    """Custom type cvIfCfgInterDigitTimeOut based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 120),
    )


_CvIfCfgInterDigitTimeOut_Type.__name__ = "Integer32"
_CvIfCfgInterDigitTimeOut_Object = MibTableColumn
cvIfCfgInterDigitTimeOut = _CvIfCfgInterDigitTimeOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 64, 1, 1, 1, 1, 11),
    _CvIfCfgInterDigitTimeOut_Type()
)
cvIfCfgInterDigitTimeOut.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvIfCfgInterDigitTimeOut.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCfgInterDigitTimeOut.setUnits("seconds")
if mibBuilder.loadTexts:
    cvIfCfgInterDigitTimeOut.setDescription("This is the inter-digit timeout that indicates the amount of time the managed system waits for a subsequent input digit from the caller. The timer is started upon receipt of an input digit and restarted as each digit is received until the destination address is identified. If the timer expires and no destination address is identified, the caller is signaled through the appropriate tone and the call is abandoned. The value of zero disables the timer. The default value of this object is 10 seconds. ")
_CvIfCfgRegionalTone_Type = CountryCode
_CvIfCfgRegionalTone_Object = MibTableColumn
cvIfCfgRegionalTone = _CvIfCfgRegionalTone_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 64, 1, 1, 1, 1, 12),
    _CvIfCfgRegionalTone_Type()
)
cvIfCfgRegionalTone.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvIfCfgRegionalTone.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCfgRegionalTone.setDescription("This object contains the country specific setting for the tone, ring, cadence parameters to be used by this interface. ")


class _CvIfCfgEchoCancelWorstERL_Type(Integer32):
    """Custom type cvIfCfgEchoCancelWorstERL based on Integer32"""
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
        *(("echoCancellerWorstERLUnknown", 1),
          ("echoCancellerWorstERL6dB", 2),
          ("echoCancellerWorstERL3dB", 3),
          ("echoCancellerWorstERL0dB", 4))
    )


_CvIfCfgEchoCancelWorstERL_Type.__name__ = "Integer32"
_CvIfCfgEchoCancelWorstERL_Object = MibTableColumn
cvIfCfgEchoCancelWorstERL = _CvIfCfgEchoCancelWorstERL_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 64, 1, 1, 1, 1, 13),
    _CvIfCfgEchoCancelWorstERL_Type()
)
cvIfCfgEchoCancelWorstERL.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvIfCfgEchoCancelWorstERL.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCfgEchoCancelWorstERL.setDescription("The object specifies the worst case Echo Return Loss for which the echo canceller must operate. To some echo cancellers this object may not apply. This object is valid if the cvIfCfgEchoCancelEnable object is 'true'. echoCancellerWorstERL6dB - 6 decibels worst case ERL. echoCancellerWorstERL3dB - 3 decibels worst case ERL. echoCancellerWorstERL0dB - 0 decibels worst case ERL. echoCancellerWorstERLUnknown - the object does not apply to this echo canceller. The default value of this object is echoCancellerWorstERL6dB unless echoCancellerWorstERLUnknown is appropriate because the echo canceller is not configurable by this object. ")


class _CvIfCfgEchoCanceller_Type(Integer32):
    """Custom type cvIfCfgEchoCanceller based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("echoCancellerStandard", 1),
          ("echoCancellerExtended", 2))
    )


_CvIfCfgEchoCanceller_Type.__name__ = "Integer32"
_CvIfCfgEchoCanceller_Object = MibTableColumn
cvIfCfgEchoCanceller = _CvIfCfgEchoCanceller_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 64, 1, 1, 1, 1, 14),
    _CvIfCfgEchoCanceller_Type()
)
cvIfCfgEchoCanceller.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCfgEchoCanceller.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCfgEchoCanceller.setDescription("The object specifies which echo canceller is present on the interface. echoCancellerStandard - for this echo canceller valid values of cvIfCfgEchoCancelCoverage are echoCanceller8ms through echoCanceller32ms; cvIfCfgEchoCancelWorstERL is not valid. echoCancellerExtended - for this echo canceller valid values of cvIfCfgEchoCancelCoverage are echoCanceller24ms through echoCanceller128ms; cvIfCfgEchoCancelWorstERL is valid. ")
_CvIfConformance_ObjectIdentity = ObjectIdentity
cvIfConformance = _CvIfConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 64, 2)
)
_CvIfCompliances_ObjectIdentity = ObjectIdentity
cvIfCompliances = _CvIfCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 64, 2, 1)
)
_CvIfGroups_ObjectIdentity = ObjectIdentity
cvIfGroups = _CvIfGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 64, 2, 2)
)

# Managed Objects groups

cvIfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 64, 2, 2, 1)
)
cvIfGroup.setObjects(
      *(("CISCO-VOICE-IF-MIB", "cvIfCfgNoiseRegEnable"),
        ("CISCO-VOICE-IF-MIB", "cvIfCfgNonLinearProcEnable"),
        ("CISCO-VOICE-IF-MIB", "cvIfCfgMusicOnHoldThreshold"),
        ("CISCO-VOICE-IF-MIB", "cvIfCfgInGain"),
        ("CISCO-VOICE-IF-MIB", "cvIfCfgOutAttn"),
        ("CISCO-VOICE-IF-MIB", "cvIfCfgEchoCancelEnable"),
        ("CISCO-VOICE-IF-MIB", "cvIfCfgEchoCancelCoverage"),
        ("CISCO-VOICE-IF-MIB", "cvIfCfgInitialDigitTimeOut"),
        ("CISCO-VOICE-IF-MIB", "cvIfCfgInterDigitTimeOut"),
        ("CISCO-VOICE-IF-MIB", "cvIfCfgRegionalTone"),
        ("CISCO-VOICE-IF-MIB", "cvIfCfgEchoCancelWorstERL"),
        ("CISCO-VOICE-IF-MIB", "cvIfCfgEchoCanceller"))
)
if mibBuilder.loadTexts:
    cvIfGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvIfGroup.setDescription("A collection of objects providing the Common Voice parameter related configuration for both analog and digital voice interfaces.")

cvIfConnectionGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 64, 2, 2, 2)
)
cvIfConnectionGroup.setObjects(
      *(("CISCO-VOICE-IF-MIB", "cvIfCfgConnectionMode"),
        ("CISCO-VOICE-IF-MIB", "cvIfCfgConnectionNumber"))
)
if mibBuilder.loadTexts:
    cvIfConnectionGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvIfConnectionGroup.setDescription("A collection of objects providing trunking or PLAR (private line automatic ringdown) related configuration for voice analog interfaces. ")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cvIfCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 64, 2, 1, 1)
)
cvIfCompliance.setObjects(
      *(("CISCO-VOICE-IF-MIB", "cvIfGroup"),
        ("CISCO-VOICE-IF-MIB", "cvIfConnectionGroup"))
)
if mibBuilder.loadTexts:
    cvIfCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvIfCompliance.setDescription("The compliance statement for entities which implement the Cisco Voice Interface MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VOICE-IF-MIB",
    **{"ciscoVoiceInterfaceMIB": ciscoVoiceInterfaceMIB,
       "cvIfObjects": cvIfObjects,
       "cvIfCfgObjects": cvIfCfgObjects,
       "cvIfCfgTable": cvIfCfgTable,
       "cvIfCfgEntry": cvIfCfgEntry,
       "cvIfCfgNoiseRegEnable": cvIfCfgNoiseRegEnable,
       "cvIfCfgNonLinearProcEnable": cvIfCfgNonLinearProcEnable,
       "cvIfCfgMusicOnHoldThreshold": cvIfCfgMusicOnHoldThreshold,
       "cvIfCfgInGain": cvIfCfgInGain,
       "cvIfCfgOutAttn": cvIfCfgOutAttn,
       "cvIfCfgEchoCancelEnable": cvIfCfgEchoCancelEnable,
       "cvIfCfgEchoCancelCoverage": cvIfCfgEchoCancelCoverage,
       "cvIfCfgConnectionMode": cvIfCfgConnectionMode,
       "cvIfCfgConnectionNumber": cvIfCfgConnectionNumber,
       "cvIfCfgInitialDigitTimeOut": cvIfCfgInitialDigitTimeOut,
       "cvIfCfgInterDigitTimeOut": cvIfCfgInterDigitTimeOut,
       "cvIfCfgRegionalTone": cvIfCfgRegionalTone,
       "cvIfCfgEchoCancelWorstERL": cvIfCfgEchoCancelWorstERL,
       "cvIfCfgEchoCanceller": cvIfCfgEchoCanceller,
       "cvIfConformance": cvIfConformance,
       "cvIfCompliances": cvIfCompliances,
       "cvIfCompliance": cvIfCompliance,
       "cvIfGroups": cvIfGroups,
       "cvIfGroup": cvIfGroup,
       "cvIfConnectionGroup": cvIfConnectionGroup}
)
