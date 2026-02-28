# SNMP MIB module (CISCO-NETSYNC-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-NETSYNC-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:53:27 2026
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
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoNetsyncMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 761)
)
if mibBuilder.loadTexts:
    ciscoNetsyncMIB.setRevisions(
        ("2010-10-15 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoNetsyncMIB.setLastUpdated("201010150000Z")
if mibBuilder.loadTexts:
    ciscoNetsyncMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoNetsyncMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-sync-e@cisco.com")
if mibBuilder.loadTexts:
    ciscoNetsyncMIB.setDescription("The Synchronous Ethernet (SyncE) MIB is defined for monitoring network synchronization based on ITU-T G.781 clock selection. Synchronous Ethernet (SyncE) is a standard defined for delivering timing to the remote NEs through a Packet Network. SyncE is well defined by ITU-T which included G.8261, G.8262, G.8264 and G.781. It leverages the PHY layer of Ethernet to transmit frequency to the remote sites. Its functionality and accuracy mimics that of the SONET/SDH network because of its physical layer characteristic. In order to allow best clock source traceabiliy, correctly define the timing source and helps preventing timing loop, Synchronization Status Message is required for SyncE. This is similar to SONET/SDH. However, since SONET/SDH use 4 bits from the two S bytes in the SONET/SDH overhead frame for such message, Ethernet relies on a different channel called ESMC (Ethernet Synchronization Messaging Channel) which is based on IEEE 802.3 Organization Specific Slow Protocol. Glossary: AIS: Alarm Indication Signal ATM: Asynchronous Transfer Mode EEC: Ethernet Equipment Clock ESMC: Ethernet Synchronization Messaging Channel QL: Quality Level SASE: Stand Alone Synchronization Equipment SSM: Synchronization Status Messaging")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiscoNetsyncIfType(TextualConvention, Integer32):
    status = "current"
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
              9)
        )
    )
    namedValues = NamedValues(
        *(("netsyncIfTypeUnknown", 1),
          ("netsyncIfTypeInternal", 2),
          ("netsyncIfTypeEthernet", 3),
          ("netsyncIfTypeSonet", 4),
          ("netsyncIfTypeTop", 5),
          ("netsyncIfTypeExt", 6),
          ("netsyncIfTypeController", 7),
          ("netsyncIfTypeGps", 8),
          ("netsyncIfTypeAtm", 9))
    )

    if mibBuilder.loadTexts:
        description = "Network synchronization clock source Interface type. Netsync interface Interface type ======================== ============== netsyncIfTypeUnknown Unknown netsyncIfTypeInternal Internal netsyncIfTypeEthernet Ethernet netsyncIfTypeSonet SONET netsyncIfTypeTop Timing Over Packet netsyncIfTypeExt External interface netsyncIfTypeController T1/E1 Controller netsyncIfTypeGps GPS netsyncIfTypeAtm ATM For external and GPS interface types, the following syntax is used for specifying an interface: <slot>/<card>/<port> <signal type> where slot : slot number of the device where card is present. card : bay number in which card is inserted. port : port number on the card. signal type: hardware signal of the specified <slot>/<card>/<port>. Examples of signal type are T1 SF and T1 ESF. "


class CiscoNetsyncNetworkOption(TextualConvention, Integer32):
    status = "current"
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
        *(("netsyncNetworkOptionUnknown", 1),
          ("netsyncNetworkOption1", 2),
          ("netsyncNetworkOption2Gen1", 3),
          ("netsyncNetworkOption2Gen2", 4),
          ("netsyncNetworkOption3", 5),
          ("netsyncNetworkOptionInvalid", 6))
    )

    if mibBuilder.loadTexts:
        description = "Network synchronization networking options. Network option Network option type =========================== =================== netsyncNetworkOptionUnknown Unknown network option netsyncNetworkOption1 Option I netsyncNetworkOption2Gen1 Option II Generation 1 netsyncNetworkOption2Gen2 Option II Generation 2 netsyncNetworkOption3 Option III netsyncNetworkOptionInvalid Invalid network option Option I refers to ITU-T Option I synchronization networks. Option II refers to ITU-T Option II synchronization networks designed for North America. Option III refers to ITU-T Option III synchronization networks designed for Japan. "
    if mibBuilder.loadTexts:
        reference = "ITU-T standard G.781"


class CiscoNetsyncEECOption(TextualConvention, Integer32):
    status = "current"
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
        *(("netsyncEECOptionUnknown", 1),
          ("netsyncEECOption1", 2),
          ("netsyncEECOption2", 3),
          ("netsyncEECOptionInvalid", 4))
    )

    if mibBuilder.loadTexts:
        description = "Network synchronization EEC (Ethernet Equipment Clock) options. The EEC options are for Synchronous Ethernet devices and define the requirements for clocks, e.g. bandwidth, frequency accuracy, holdover and noise generation. Two options are defined: EEC-Option 1: Designed to interwork with network optimized for the 2048 kbit/s hierarchy. EEC-Option 2: Designed to interwork with network optimized for the 1544 kbit/s hierarchy. netsyncEECOptionUnknown Unknown netsyncEECOption1 EEC option 1 netsyncEECOption2 EEC option 2 netsyncEECOptionInvalid Invalid EEC option "
    if mibBuilder.loadTexts:
        reference = "ITU-T standard G.781"


class CiscoNetsyncQLMode(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("netsyncQLModeUnknown", 1),
          ("netsyncQLModeQlDisabled", 2),
          ("netsyncQLModeQlEnabled", 3))
    )

    if mibBuilder.loadTexts:
        description = "The clock mode of the network synchronization clock selection process as described in ITU-T standard G.781 section 5.12. G.781 clock selection runs in one of two clock modes: QL (Quality Level) enabled mode and QL disabled mode. netsyncQLModeUnknown - QL mode unknown netsyncQLModeQlDisabled - QL-disabled mode; clock selection is running in QL disabled mode, which primarily considers the source's priority as the clock selection criteria. netsyncQLModeQlEnabled - QL-enabled mode clock selection is running in QL enabled mode, which primarily considers the source's clock quality level and priority as the clock selection criteria. "
    if mibBuilder.loadTexts:
        reference = "ITU-T standard G.781 section 5.12"


class CiscoNetsyncClockMode(TextualConvention, Integer32):
    status = "current"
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
        *(("netsyncClockModeUnknown", 1),
          ("netsyncClockModeFreerun", 2),
          ("netsyncClockModeHoldover", 3),
          ("netsyncClockModeLocked", 4))
    )

    if mibBuilder.loadTexts:
        description = "Clock operating mode: netsyncClockModeUnknown - system is unable to determine the operating mode. netsyncClockModeFreerun - free-running mode. netsyncClockModeHoldover - holdover mode. netsyncClockModeLocked - a valid clock source is locked. "


class CiscoNetsyncQualityLevel(TextualConvention, Integer32):
    status = "current"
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
              12,
              13,
              14,
              15,
              16,
              17,
              18,
              19,
              20,
              21,
              22,
              23,
              24,
              25,
              26,
              27,
              28,
              29,
              30,
              31,
              32,
              33,
              34,
              35,
              36)
        )
    )
    namedValues = NamedValues(
        *(("netsyncQualityLevelNULL", 1),
          ("netsyncQualityLevelDNU", 2),
          ("netsyncQualityLevelDUS", 3),
          ("netsyncQualityLevelFAILED", 4),
          ("netsyncQualityLevelINV0", 5),
          ("netsyncQualityLevelINV1", 6),
          ("netsyncQualityLevelINV2", 7),
          ("netsyncQualityLevelINV3", 8),
          ("netsyncQualityLevelINV4", 9),
          ("netsyncQualityLevelINV5", 10),
          ("netsyncQualityLevelINV6", 11),
          ("netsyncQualityLevelINV7", 12),
          ("netsyncQualityLevelINV8", 13),
          ("netsyncQualityLevelINV9", 14),
          ("netsyncQualityLevelINV10", 15),
          ("netsyncQualityLevelINV11", 16),
          ("netsyncQualityLevelINV12", 17),
          ("netsyncQualityLevelINV13", 18),
          ("netsyncQualityLevelINV14", 19),
          ("netsyncQualityLevelINV15", 20),
          ("netsyncQualityLevelNSUPP", 21),
          ("netsyncQualityLevelPRC", 22),
          ("netsyncQualityLevelPROV", 23),
          ("netsyncQualityLevelPRS", 24),
          ("netsyncQualityLevelSEC", 25),
          ("netsyncQualityLevelSMC", 26),
          ("netsyncQualityLevelSSUA", 27),
          ("netsyncQualityLevelSSUB", 28),
          ("netsyncQualityLevelST2", 29),
          ("netsyncQualityLevelST3", 30),
          ("netsyncQualityLevelST3E", 31),
          ("netsyncQualityLevelST4", 32),
          ("netsyncQualityLevelSTU", 33),
          ("netsyncQualityLevelTNC", 34),
          ("netsyncQualityLevelUNC", 35),
          ("netsyncQualityLevelUNK", 36))
    )

    if mibBuilder.loadTexts:
        description = "Clock source QL (quality level) is defined in ITU-T G.781 section 5.4 to reflect the synchronization quality within a network Option, i.e. I, II, and III. The following clock source quality levels are defined for the synchronization process of Option I: QL-PRC Primary reference clock QL-SSU-A Type I or V slave clock defined in ITU-T G.811 QL-SSU-B Type VI slave clock defined in ITU-T G.812 QL-SEC Synchronous equipment clock QL-DNU Do not use for synchronization QL-INVx Unallocated SSM value, where x represent the value of SSM received QL-FAILED Signal failure state QL-UNC Unconnected to an input QL-NSUPP Not supporting the SSM processing The following clock source quality levels are defined for the synchronization process of Option II: QL-PRS PRS traceable QL-STU Synchronized; traceability unknown QL-ST2 Stratum 2 QL-TNC Transit node clock QL-ST3E Stratum 3E QL-ST3 Stratum 3 QL-SMC SONET clock self timed QL-ST4 Stratum 4 freerun QL-PROV Provisionable by the network operator QL-DUS Do not use for synchronization QL-INVx Unallocated SSM value, where x represent the value of SSM received QL-FAILED Signal failure state QL-UNC Unconnected to an input QL-NSUPP Not supporting the SSM processing The following clock source quality levels are defined for the synchronization process of Option III: QL-UNK Unknown clock source QL-SEC Synchronous equipment clock QL-INVx Unallocated SSM value, where x represent the value of SSM received QL-FAILED Signal failure state QL-UNC Unconnected to an input QL-NSUPP Not supporting the SSM processing "
    if mibBuilder.loadTexts:
        reference = "ITU-T standard G.781 section 5.4"


class CiscoNetsyncSSMCap(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("netsyncSSMCapNone", 1),
          ("netsyncSSMCapTxRx", 2),
          ("netsyncSSMCapTx", 3),
          ("netsyncSSMCapRx", 4),
          ("netsyncSSMCapInvalid", 5))
    )

    if mibBuilder.loadTexts:
        description = "Network synchronization clock source interface SSM (Synchronization Status Message) capability. SSM Capability Capability information ===================== ====================== netsyncSSMCapNone No SSM capability netsyncSSMCapTxRx To transmit and receive SSM netsyncSSMCapTx To transmit SSM only netsyncSSMCapRx To receive SSM only netsyncSSMCapInvalid Capability invalid or unsupported "


class CiscoNetsyncESMCCap(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("netsyncESMCCapNone", 1),
          ("netsyncESMCCapTxRx", 2),
          ("netsyncESMCCapTx", 3),
          ("netsyncESMCCapRx", 4),
          ("netsyncESMCCapInvalid", 5))
    )

    if mibBuilder.loadTexts:
        description = "Network synchronization clock source interface ESMC (Ethernet Synchronization Messaging Channel) capability. ESMC Capability Capability information ====================== ====================== netsyncESMCCapNone No ESMC capability netsyncESMCCapTxRx To transmit and receive ESMC netsyncESMCCapTx To transmit SSM only netsyncESMCCapRx To receive SSM only netsyncESMCCapInvalid Capability invalid or unsupported "


class CiscoNetsyncAlarmInfo(TextualConvention, Bits):
    status = "current"
    namedValues = NamedValues(
        *(("netsyncSrcAlarmReasonAIS", 0),
          ("netsyncSrcAlarmReasonOOR", 1),
          ("netsyncSrcAlarmReasonOIR", 2),
          ("netsyncSrcAlarmReasonInternal", 3))
    )
    if mibBuilder.loadTexts:
        description = "Input clock source's alarm reasons: netsyncSrcAlarmReasonAIS - Alarm Indication Signal netsyncSrcAlarmReasonOOR - Out of range netsyncSrcAlarmReasonOIR - Online Insertion Removal netsyncSrcAlarmReasonInternal - Internal"


# MIB Managed Objects in the order of their OIDs

_CiscoNetsyncMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoNetsyncMIBNotifs = _CiscoNetsyncMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 0)
)
_CiscoNetsyncMIBObjects_ObjectIdentity = ObjectIdentity
ciscoNetsyncMIBObjects = _CiscoNetsyncMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1)
)
_CiscoNetsyncMIBTables_ObjectIdentity = ObjectIdentity
ciscoNetsyncMIBTables = _CiscoNetsyncMIBTables_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1)
)
_CnsClkSelGlobalTable_Object = MibTable
cnsClkSelGlobalTable = _CnsClkSelGlobalTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cnsClkSelGlobalTable.setStatus("current")
if mibBuilder.loadTexts:
    cnsClkSelGlobalTable.setDescription("G.781 clock selection process table. This table contains the global parameters for the G.781 clock selection process.")
_CnsClkSelGlobalEntry_Object = MibTableRow
cnsClkSelGlobalEntry = _CnsClkSelGlobalEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 1, 1)
)
cnsClkSelGlobalEntry.setIndexNames(
    (0, "CISCO-NETSYNC-MIB", "cnsClkSelGloProcIndex"),
)
if mibBuilder.loadTexts:
    cnsClkSelGlobalEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnsClkSelGlobalEntry.setDescription("An entry is added to cnsClkSelGlobalTable when G.781 clock selection is enabled in the device configuration. The entry is removed when G.781 clock selection is removed from the configuration.")


class _CnsClkSelGloProcIndex_Type(Unsigned32):
    """Custom type cnsClkSelGloProcIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CnsClkSelGloProcIndex_Type.__name__ = "Unsigned32"
_CnsClkSelGloProcIndex_Object = MibTableColumn
cnsClkSelGloProcIndex = _CnsClkSelGloProcIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 1, 1, 1),
    _CnsClkSelGloProcIndex_Type()
)
cnsClkSelGloProcIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnsClkSelGloProcIndex.setStatus("current")
if mibBuilder.loadTexts:
    cnsClkSelGloProcIndex.setDescription("An index that uniquely represents a clock selection process. This index is assigned arbitrarily by the system and may not be persistent across reboots.")
_CnsClkSelGlobProcessMode_Type = CiscoNetsyncQLMode
_CnsClkSelGlobProcessMode_Object = MibTableColumn
cnsClkSelGlobProcessMode = _CnsClkSelGlobProcessMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 1, 1, 2),
    _CnsClkSelGlobProcessMode_Type()
)
cnsClkSelGlobProcessMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsClkSelGlobProcessMode.setStatus("current")
if mibBuilder.loadTexts:
    cnsClkSelGlobProcessMode.setDescription("This object indicates the QL mode of the network synchronization clock selection process as described in ITU-T standard G.781 section 5.12. ")
_CnsClkSelGlobClockMode_Type = CiscoNetsyncClockMode
_CnsClkSelGlobClockMode_Object = MibTableColumn
cnsClkSelGlobClockMode = _CnsClkSelGlobClockMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 1, 1, 3),
    _CnsClkSelGlobClockMode_Type()
)
cnsClkSelGlobClockMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsClkSelGlobClockMode.setStatus("current")
if mibBuilder.loadTexts:
    cnsClkSelGlobClockMode.setDescription("This object indicates the operating mode of the system clock.")


class _CnsClkSelGlobNetsyncEnable_Type(TruthValue):
    """Custom type cnsClkSelGlobNetsyncEnable based on TruthValue"""
    defaultValue = 2


_CnsClkSelGlobNetsyncEnable_Type.__name__ = "TruthValue"
_CnsClkSelGlobNetsyncEnable_Object = MibTableColumn
cnsClkSelGlobNetsyncEnable = _CnsClkSelGlobNetsyncEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 1, 1, 4),
    _CnsClkSelGlobNetsyncEnable_Type()
)
cnsClkSelGlobNetsyncEnable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsClkSelGlobNetsyncEnable.setStatus("current")
if mibBuilder.loadTexts:
    cnsClkSelGlobNetsyncEnable.setDescription("This object indicates whether the G.781 clock selection is enabled or not. 'true' - G.781 clock selection is enabled 'false' - G.781 clock selection is disabled")


class _CnsClkSelGlobRevertiveMode_Type(TruthValue):
    """Custom type cnsClkSelGlobRevertiveMode based on TruthValue"""
    defaultValue = 2


_CnsClkSelGlobRevertiveMode_Type.__name__ = "TruthValue"
_CnsClkSelGlobRevertiveMode_Object = MibTableColumn
cnsClkSelGlobRevertiveMode = _CnsClkSelGlobRevertiveMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 1, 1, 5),
    _CnsClkSelGlobRevertiveMode_Type()
)
cnsClkSelGlobRevertiveMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsClkSelGlobRevertiveMode.setStatus("current")
if mibBuilder.loadTexts:
    cnsClkSelGlobRevertiveMode.setDescription("This object indicates the revertive mode setting in the G.781 clock selection process. The switching of clock sources can be made revertive or non-revertive. In non-revertive mode, an alternate clock source is maintained even after the original clock source has recovered from the failure that caused the switch. In revertive mode, the clock selection process switches back to the original clock source after recovering from the failure.")


class _CnsClkSelGlobESMCMode_Type(TruthValue):
    """Custom type cnsClkSelGlobESMCMode based on TruthValue"""
    defaultValue = 2


_CnsClkSelGlobESMCMode_Type.__name__ = "TruthValue"
_CnsClkSelGlobESMCMode_Object = MibTableColumn
cnsClkSelGlobESMCMode = _CnsClkSelGlobESMCMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 1, 1, 6),
    _CnsClkSelGlobESMCMode_Type()
)
cnsClkSelGlobESMCMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsClkSelGlobESMCMode.setStatus("current")
if mibBuilder.loadTexts:
    cnsClkSelGlobESMCMode.setDescription("This object indicates if global ESMC is enabled. With ESMC enabled globally, the system is capable of handling ESMC messages.")


class _CnsClkSelGlobEECOption_Type(CiscoNetsyncEECOption):
    """Custom type cnsClkSelGlobEECOption based on CiscoNetsyncEECOption"""
    defaultValue = 1


_CnsClkSelGlobEECOption_Type.__name__ = "CiscoNetsyncEECOption"
_CnsClkSelGlobEECOption_Object = MibTableColumn
cnsClkSelGlobEECOption = _CnsClkSelGlobEECOption_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 1, 1, 7),
    _CnsClkSelGlobEECOption_Type()
)
cnsClkSelGlobEECOption.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsClkSelGlobEECOption.setStatus("current")
if mibBuilder.loadTexts:
    cnsClkSelGlobEECOption.setReference("ITU-T standard G.781")
if mibBuilder.loadTexts:
    cnsClkSelGlobEECOption.setDescription("This object indicates the network synchronization EEC (Ethernet Equipment Clock) option.")


class _CnsClkSelGlobNetworkOption_Type(CiscoNetsyncNetworkOption):
    """Custom type cnsClkSelGlobNetworkOption based on CiscoNetsyncNetworkOption"""
    defaultValue = 1


_CnsClkSelGlobNetworkOption_Type.__name__ = "CiscoNetsyncNetworkOption"
_CnsClkSelGlobNetworkOption_Object = MibTableColumn
cnsClkSelGlobNetworkOption = _CnsClkSelGlobNetworkOption_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 1, 1, 8),
    _CnsClkSelGlobNetworkOption_Type()
)
cnsClkSelGlobNetworkOption.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsClkSelGlobNetworkOption.setStatus("current")
if mibBuilder.loadTexts:
    cnsClkSelGlobNetworkOption.setReference("ITU-T standard G.781")
if mibBuilder.loadTexts:
    cnsClkSelGlobNetworkOption.setDescription("This object indicates the synchronization network option.")


class _CnsClkSelGlobHoldoffTime_Type(Unsigned32):
    """Custom type cnsClkSelGlobHoldoffTime based on Unsigned32"""
    defaultValue = 300

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CnsClkSelGlobHoldoffTime_Type.__name__ = "Unsigned32"
_CnsClkSelGlobHoldoffTime_Object = MibTableColumn
cnsClkSelGlobHoldoffTime = _CnsClkSelGlobHoldoffTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 1, 1, 9),
    _CnsClkSelGlobHoldoffTime_Type()
)
cnsClkSelGlobHoldoffTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsClkSelGlobHoldoffTime.setStatus("current")
if mibBuilder.loadTexts:
    cnsClkSelGlobHoldoffTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cnsClkSelGlobHoldoffTime.setReference("ITU-T standard G.781 section 5.8")
if mibBuilder.loadTexts:
    cnsClkSelGlobHoldoffTime.setDescription("This object indicates the global holdoff time in the G.781 clock selection process.")


class _CnsClkSelGlobWtrTime_Type(Unsigned32):
    """Custom type cnsClkSelGlobWtrTime based on Unsigned32"""
    defaultValue = 300

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CnsClkSelGlobWtrTime_Type.__name__ = "Unsigned32"
_CnsClkSelGlobWtrTime_Object = MibTableColumn
cnsClkSelGlobWtrTime = _CnsClkSelGlobWtrTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 1, 1, 10),
    _CnsClkSelGlobWtrTime_Type()
)
cnsClkSelGlobWtrTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsClkSelGlobWtrTime.setStatus("current")
if mibBuilder.loadTexts:
    cnsClkSelGlobWtrTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cnsClkSelGlobWtrTime.setReference("ITU-T standard G.781 section 5.9")
if mibBuilder.loadTexts:
    cnsClkSelGlobWtrTime.setDescription("This object indicates the global wait-to-restore time in the G.781 clock selection process.")


class _CnsClkSelGlobNofSources_Type(Unsigned32):
    """Custom type cnsClkSelGlobNofSources based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CnsClkSelGlobNofSources_Type.__name__ = "Unsigned32"
_CnsClkSelGlobNofSources_Object = MibTableColumn
cnsClkSelGlobNofSources = _CnsClkSelGlobNofSources_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 1, 1, 11),
    _CnsClkSelGlobNofSources_Type()
)
cnsClkSelGlobNofSources.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsClkSelGlobNofSources.setStatus("current")
if mibBuilder.loadTexts:
    cnsClkSelGlobNofSources.setUnits("clock sources")
if mibBuilder.loadTexts:
    cnsClkSelGlobNofSources.setDescription("This object indicates the number of synchronization sources currently configured for the G.781 clock selection process.")
_CnsClkSelGlobLastHoldoverSeconds_Type = Gauge32
_CnsClkSelGlobLastHoldoverSeconds_Object = MibTableColumn
cnsClkSelGlobLastHoldoverSeconds = _CnsClkSelGlobLastHoldoverSeconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 1, 1, 12),
    _CnsClkSelGlobLastHoldoverSeconds_Type()
)
cnsClkSelGlobLastHoldoverSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsClkSelGlobLastHoldoverSeconds.setStatus("current")
if mibBuilder.loadTexts:
    cnsClkSelGlobLastHoldoverSeconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cnsClkSelGlobLastHoldoverSeconds.setDescription("This object indicates the duration of the last holdover period in seconds. If the holdover duration is less than a second, the object will carry the value zero.")
_CnsClkSelGlobCurrHoldoverSeconds_Type = Gauge32
_CnsClkSelGlobCurrHoldoverSeconds_Object = MibTableColumn
cnsClkSelGlobCurrHoldoverSeconds = _CnsClkSelGlobCurrHoldoverSeconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 1, 1, 13),
    _CnsClkSelGlobCurrHoldoverSeconds_Type()
)
cnsClkSelGlobCurrHoldoverSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsClkSelGlobCurrHoldoverSeconds.setStatus("current")
if mibBuilder.loadTexts:
    cnsClkSelGlobCurrHoldoverSeconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cnsClkSelGlobCurrHoldoverSeconds.setDescription("This object indicates the duration of the current holdover period. If a system clock is in holdover mode, the object carries the current holdover duration in seconds. If the system clock is not in holdover, the object carries the value 0.")
_CnsSelectedInputSourceTable_Object = MibTable
cnsSelectedInputSourceTable = _CnsSelectedInputSourceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cnsSelectedInputSourceTable.setStatus("current")
if mibBuilder.loadTexts:
    cnsSelectedInputSourceTable.setDescription("T0 selected clock source table. This table contains the selected clock source for the input T0 clock.")
_CnsSelectedInputSourceEntry_Object = MibTableRow
cnsSelectedInputSourceEntry = _CnsSelectedInputSourceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 2, 1)
)
cnsSelectedInputSourceEntry.setIndexNames(
    (0, "CISCO-NETSYNC-MIB", "cnsSelInpSrcNetsyncIndex"),
)
if mibBuilder.loadTexts:
    cnsSelectedInputSourceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnsSelectedInputSourceEntry.setDescription("An entry is created in the table when the G.781 clock selection process has successfully selected a T0 clock source. The entry shall remain during the time the G.781 clock selection process remains enabled.")


class _CnsSelInpSrcNetsyncIndex_Type(Unsigned32):
    """Custom type cnsSelInpSrcNetsyncIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CnsSelInpSrcNetsyncIndex_Type.__name__ = "Unsigned32"
_CnsSelInpSrcNetsyncIndex_Object = MibTableColumn
cnsSelInpSrcNetsyncIndex = _CnsSelInpSrcNetsyncIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 2, 1, 1),
    _CnsSelInpSrcNetsyncIndex_Type()
)
cnsSelInpSrcNetsyncIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnsSelInpSrcNetsyncIndex.setStatus("current")
if mibBuilder.loadTexts:
    cnsSelInpSrcNetsyncIndex.setDescription("An index that uniquely represents an entry in this table. This index is assigned arbitrarily by the clock selection process and may not be persistent across reboots.")


class _CnsSelInpSrcName_Type(SnmpAdminString):
    """Custom type cnsSelInpSrcName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CnsSelInpSrcName_Type.__name__ = "SnmpAdminString"
_CnsSelInpSrcName_Object = MibTableColumn
cnsSelInpSrcName = _CnsSelInpSrcName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 2, 1, 2),
    _CnsSelInpSrcName_Type()
)
cnsSelInpSrcName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsSelInpSrcName.setStatus("current")
if mibBuilder.loadTexts:
    cnsSelInpSrcName.setDescription("This object indicates the name of the selected T0 clock.")
_CnsSelInpSrcIntfType_Type = CiscoNetsyncIfType
_CnsSelInpSrcIntfType_Object = MibTableColumn
cnsSelInpSrcIntfType = _CnsSelInpSrcIntfType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 2, 1, 3),
    _CnsSelInpSrcIntfType_Type()
)
cnsSelInpSrcIntfType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsSelInpSrcIntfType.setStatus("current")
if mibBuilder.loadTexts:
    cnsSelInpSrcIntfType.setDescription("This object indicates the type of the selected T0 clock.")
_CnsSelInpSrcQualityLevel_Type = CiscoNetsyncQualityLevel
_CnsSelInpSrcQualityLevel_Object = MibTableColumn
cnsSelInpSrcQualityLevel = _CnsSelInpSrcQualityLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 2, 1, 4),
    _CnsSelInpSrcQualityLevel_Type()
)
cnsSelInpSrcQualityLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsSelInpSrcQualityLevel.setStatus("current")
if mibBuilder.loadTexts:
    cnsSelInpSrcQualityLevel.setDescription("This object indicates the selected T0 clock source's effective quality level, which is the derived clock quality based on the three factors: (a) Received quality level. (b) Configured Rx quality level. This factor supersedes (a). (c) System overridden quality level as a result of exceptional events such as signal failure or ESMC failure. This factor supersedes (a) and (b).")


class _CnsSelInpSrcPriority_Type(Unsigned32):
    """Custom type cnsSelInpSrcPriority based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1024),
    )


_CnsSelInpSrcPriority_Type.__name__ = "Unsigned32"
_CnsSelInpSrcPriority_Object = MibTableColumn
cnsSelInpSrcPriority = _CnsSelInpSrcPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 2, 1, 5),
    _CnsSelInpSrcPriority_Type()
)
cnsSelInpSrcPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsSelInpSrcPriority.setStatus("current")
if mibBuilder.loadTexts:
    cnsSelInpSrcPriority.setReference("ITU-T standard G.781 section 5.10")
if mibBuilder.loadTexts:
    cnsSelInpSrcPriority.setDescription("This object indicates the configured priority of the selected T0 clock. A smaller value represents a higher priority.")
_CnsSelInpSrcTimestamp_Type = TimeStamp
_CnsSelInpSrcTimestamp_Object = MibTableColumn
cnsSelInpSrcTimestamp = _CnsSelInpSrcTimestamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 2, 1, 6),
    _CnsSelInpSrcTimestamp_Type()
)
cnsSelInpSrcTimestamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsSelInpSrcTimestamp.setStatus("current")
if mibBuilder.loadTexts:
    cnsSelInpSrcTimestamp.setDescription("This object indicates the timestamp of the T0 clock source being selected by the G.781 clock selection process.")
_CnsSelInpSrcFSW_Type = TruthValue
_CnsSelInpSrcFSW_Object = MibTableColumn
cnsSelInpSrcFSW = _CnsSelInpSrcFSW_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 2, 1, 7),
    _CnsSelInpSrcFSW_Type()
)
cnsSelInpSrcFSW.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsSelInpSrcFSW.setStatus("current")
if mibBuilder.loadTexts:
    cnsSelInpSrcFSW.setReference("ITU-T standard G.781 section 5.11.2.2")
if mibBuilder.loadTexts:
    cnsSelInpSrcFSW.setDescription("This object indicates the forced switching flag. Forced switching, as described in G.781, is used to override the currently selected synchronization source. The 'true' value indicates the currently selected clock source is a result of the forced switching. The 'false' value indicates the currently selected clock source is not a result of forced switching.")
_CnsSelInpSrcMSW_Type = TruthValue
_CnsSelInpSrcMSW_Object = MibTableColumn
cnsSelInpSrcMSW = _CnsSelInpSrcMSW_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 2, 1, 8),
    _CnsSelInpSrcMSW_Type()
)
cnsSelInpSrcMSW.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsSelInpSrcMSW.setStatus("current")
if mibBuilder.loadTexts:
    cnsSelInpSrcMSW.setReference("ITU-T standard G.781 section 5.11.2.3")
if mibBuilder.loadTexts:
    cnsSelInpSrcMSW.setDescription("This object indicates the manual switching flag. The 'true' value indicates the currently selected clock source is a result of the manual switch command. The command allows a user to select a synchronization source assuming it is enabled, not locked out, not in signal fail condition, and has a QL better than DNU in QL-enabled mode. Furthermore, in QL-enabled mode, a manual switch can be performed only to a source which has the highest available QL.")
_CnsInputSourceTable_Object = MibTable
cnsInputSourceTable = _CnsInputSourceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cnsInputSourceTable.setStatus("current")
if mibBuilder.loadTexts:
    cnsInputSourceTable.setDescription("T0 clock source table. This table contains a list of input sources for input T0 clock selection.")
_CnsInputSourceEntry_Object = MibTableRow
cnsInputSourceEntry = _CnsInputSourceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 3, 1)
)
cnsInputSourceEntry.setIndexNames(
    (0, "CISCO-NETSYNC-MIB", "cnsInpSrcNetsyncIndex"),
)
if mibBuilder.loadTexts:
    cnsInputSourceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnsInputSourceEntry.setDescription("An entry is created in the table when a user adds a T0 clock source in the configuration. An entry is removed in the table when a user removes a T0 clock source from the configuration.")


class _CnsInpSrcNetsyncIndex_Type(Unsigned32):
    """Custom type cnsInpSrcNetsyncIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CnsInpSrcNetsyncIndex_Type.__name__ = "Unsigned32"
_CnsInpSrcNetsyncIndex_Object = MibTableColumn
cnsInpSrcNetsyncIndex = _CnsInpSrcNetsyncIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 3, 1, 1),
    _CnsInpSrcNetsyncIndex_Type()
)
cnsInpSrcNetsyncIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnsInpSrcNetsyncIndex.setStatus("current")
if mibBuilder.loadTexts:
    cnsInpSrcNetsyncIndex.setDescription("An index that uniquely represents an entry in this table. This index is assigned arbitrarily by the clock selection process and may not be persistent across reboots.")


class _CnsInpSrcName_Type(SnmpAdminString):
    """Custom type cnsInpSrcName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CnsInpSrcName_Type.__name__ = "SnmpAdminString"
_CnsInpSrcName_Object = MibTableColumn
cnsInpSrcName = _CnsInpSrcName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 3, 1, 2),
    _CnsInpSrcName_Type()
)
cnsInpSrcName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsInpSrcName.setStatus("current")
if mibBuilder.loadTexts:
    cnsInpSrcName.setDescription("This object indicates the name of an input clock source configured for the T0 clock selection.")
_CnsInpSrcIntfType_Type = CiscoNetsyncIfType
_CnsInpSrcIntfType_Object = MibTableColumn
cnsInpSrcIntfType = _CnsInpSrcIntfType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 3, 1, 3),
    _CnsInpSrcIntfType_Type()
)
cnsInpSrcIntfType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsInpSrcIntfType.setStatus("current")
if mibBuilder.loadTexts:
    cnsInpSrcIntfType.setDescription("This object indicates the type of an input clock source configured for the T0 clock selection.")


class _CnsInpSrcPriority_Type(Unsigned32):
    """Custom type cnsInpSrcPriority based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1024),
    )


_CnsInpSrcPriority_Type.__name__ = "Unsigned32"
_CnsInpSrcPriority_Object = MibTableColumn
cnsInpSrcPriority = _CnsInpSrcPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 3, 1, 4),
    _CnsInpSrcPriority_Type()
)
cnsInpSrcPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsInpSrcPriority.setStatus("current")
if mibBuilder.loadTexts:
    cnsInpSrcPriority.setReference("ITU-T standard G.781 section 5.10")
if mibBuilder.loadTexts:
    cnsInpSrcPriority.setDescription("This object indicates the priority of an input clock source configured for the T0 clock selection. A smaller value represents a higher priority.")
_CnsInpSrcESMCCap_Type = CiscoNetsyncESMCCap
_CnsInpSrcESMCCap_Object = MibTableColumn
cnsInpSrcESMCCap = _CnsInpSrcESMCCap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 3, 1, 5),
    _CnsInpSrcESMCCap_Type()
)
cnsInpSrcESMCCap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsInpSrcESMCCap.setStatus("current")
if mibBuilder.loadTexts:
    cnsInpSrcESMCCap.setDescription("This object indicates the ESMC capability of an input clock source configured for the T0 clock selection. This is applicable only to Synchronous Ethernet input clock source identified by cnsInpSrcIntfType 'netsyncIfTypeEthernet'.")
_CnsInpSrcSSMCap_Type = CiscoNetsyncSSMCap
_CnsInpSrcSSMCap_Object = MibTableColumn
cnsInpSrcSSMCap = _CnsInpSrcSSMCap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 3, 1, 6),
    _CnsInpSrcSSMCap_Type()
)
cnsInpSrcSSMCap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsInpSrcSSMCap.setStatus("current")
if mibBuilder.loadTexts:
    cnsInpSrcSSMCap.setDescription("This object indicates the SSM capability of an input clock source configured for the T0 clock selection. This is applicable only to any synchronous interface clock source except SyncE interface, which is identified by cnsInpSrcIntfType 'netsyncIfTypeEthernet'.")
_CnsInpSrcQualityLevelTxCfg_Type = CiscoNetsyncQualityLevel
_CnsInpSrcQualityLevelTxCfg_Object = MibTableColumn
cnsInpSrcQualityLevelTxCfg = _CnsInpSrcQualityLevelTxCfg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 3, 1, 7),
    _CnsInpSrcQualityLevelTxCfg_Type()
)
cnsInpSrcQualityLevelTxCfg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsInpSrcQualityLevelTxCfg.setStatus("current")
if mibBuilder.loadTexts:
    cnsInpSrcQualityLevelTxCfg.setDescription("This object indicates the configured transmit clock quality level of an input clock source.")
_CnsInpSrcQualityLevelRxCfg_Type = CiscoNetsyncQualityLevel
_CnsInpSrcQualityLevelRxCfg_Object = MibTableColumn
cnsInpSrcQualityLevelRxCfg = _CnsInpSrcQualityLevelRxCfg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 3, 1, 8),
    _CnsInpSrcQualityLevelRxCfg_Type()
)
cnsInpSrcQualityLevelRxCfg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsInpSrcQualityLevelRxCfg.setStatus("current")
if mibBuilder.loadTexts:
    cnsInpSrcQualityLevelRxCfg.setDescription("This object indicates the configured receive clock quality level of an input clock source.")
_CnsInpSrcQualityLevelTx_Type = CiscoNetsyncQualityLevel
_CnsInpSrcQualityLevelTx_Object = MibTableColumn
cnsInpSrcQualityLevelTx = _CnsInpSrcQualityLevelTx_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 3, 1, 9),
    _CnsInpSrcQualityLevelTx_Type()
)
cnsInpSrcQualityLevelTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsInpSrcQualityLevelTx.setStatus("current")
if mibBuilder.loadTexts:
    cnsInpSrcQualityLevelTx.setDescription("This object indicates the most recent clock quality level transmitted on the input clock source.")
_CnsInpSrcQualityLevelRx_Type = CiscoNetsyncQualityLevel
_CnsInpSrcQualityLevelRx_Object = MibTableColumn
cnsInpSrcQualityLevelRx = _CnsInpSrcQualityLevelRx_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 3, 1, 10),
    _CnsInpSrcQualityLevelRx_Type()
)
cnsInpSrcQualityLevelRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsInpSrcQualityLevelRx.setStatus("current")
if mibBuilder.loadTexts:
    cnsInpSrcQualityLevelRx.setDescription("This object indicates the last clock quality level received on the input clock source.")
_CnsInpSrcQualityLevel_Type = CiscoNetsyncQualityLevel
_CnsInpSrcQualityLevel_Object = MibTableColumn
cnsInpSrcQualityLevel = _CnsInpSrcQualityLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 3, 1, 11),
    _CnsInpSrcQualityLevel_Type()
)
cnsInpSrcQualityLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsInpSrcQualityLevel.setStatus("current")
if mibBuilder.loadTexts:
    cnsInpSrcQualityLevel.setDescription("This object indicates the current clock quality level of the input clock source. This is the effective quality which is derived from three values: 1) most recent clock quality level received, 2) forced clock quality level (entered via configuration) 3) overridden clock quality level as a result of line protocol down, signal failure, or alarms.")


class _CnsInpSrcHoldoffTime_Type(Unsigned32):
    """Custom type cnsInpSrcHoldoffTime based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CnsInpSrcHoldoffTime_Type.__name__ = "Unsigned32"
_CnsInpSrcHoldoffTime_Object = MibTableColumn
cnsInpSrcHoldoffTime = _CnsInpSrcHoldoffTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 3, 1, 12),
    _CnsInpSrcHoldoffTime_Type()
)
cnsInpSrcHoldoffTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsInpSrcHoldoffTime.setStatus("current")
if mibBuilder.loadTexts:
    cnsInpSrcHoldoffTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cnsInpSrcHoldoffTime.setReference("ITU-T standard G.781 section 5.8")
if mibBuilder.loadTexts:
    cnsInpSrcHoldoffTime.setDescription("This object indicates the hold-off time value of an input clock source. The hold-off time prevents short activation of signal failure is passed to the selection process. When a signal failure event is reported on a clock source, it waits the duration of the hold-off time before declaring signal failure on the clock source.")


class _CnsInpSrcWtrTime_Type(Unsigned32):
    """Custom type cnsInpSrcWtrTime based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CnsInpSrcWtrTime_Type.__name__ = "Unsigned32"
_CnsInpSrcWtrTime_Object = MibTableColumn
cnsInpSrcWtrTime = _CnsInpSrcWtrTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 3, 1, 13),
    _CnsInpSrcWtrTime_Type()
)
cnsInpSrcWtrTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsInpSrcWtrTime.setStatus("current")
if mibBuilder.loadTexts:
    cnsInpSrcWtrTime.setUnits("Seconds")
if mibBuilder.loadTexts:
    cnsInpSrcWtrTime.setReference("ITU-T standard G.781 section 5.9")
if mibBuilder.loadTexts:
    cnsInpSrcWtrTime.setDescription("This object indicates the wait-to-restore time value of an input clock source. The wait-to-restore time ensures that a previous failed synchronization source is only again considered as available by the selection process if it is fault-free for a certain time. When a signal failure condition is cleared on a clock source, it waits the duration of the wait-to-restore time before clearing the signal failure status on the clock source.")
_CnsInpSrcLockout_Type = TruthValue
_CnsInpSrcLockout_Object = MibTableColumn
cnsInpSrcLockout = _CnsInpSrcLockout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 3, 1, 14),
    _CnsInpSrcLockout_Type()
)
cnsInpSrcLockout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsInpSrcLockout.setStatus("current")
if mibBuilder.loadTexts:
    cnsInpSrcLockout.setReference("ITU-T standard G.781 section 5.11.1")
if mibBuilder.loadTexts:
    cnsInpSrcLockout.setDescription("This object indicates whether or not the lockout command has been applied to a clock source. The 'true' value means the clock source is not considered by the selection process.")
_CnsInpSrcSignalFailure_Type = TruthValue
_CnsInpSrcSignalFailure_Object = MibTableColumn
cnsInpSrcSignalFailure = _CnsInpSrcSignalFailure_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 3, 1, 15),
    _CnsInpSrcSignalFailure_Type()
)
cnsInpSrcSignalFailure.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsInpSrcSignalFailure.setStatus("current")
if mibBuilder.loadTexts:
    cnsInpSrcSignalFailure.setReference("ITU-T standard G.781 section 5.7")
if mibBuilder.loadTexts:
    cnsInpSrcSignalFailure.setDescription("This object indicates whether or not a signal failure event is currently being reported on the input clock source.")
_CnsInpSrcAlarm_Type = TruthValue
_CnsInpSrcAlarm_Object = MibTableColumn
cnsInpSrcAlarm = _CnsInpSrcAlarm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 3, 1, 16),
    _CnsInpSrcAlarm_Type()
)
cnsInpSrcAlarm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsInpSrcAlarm.setStatus("current")
if mibBuilder.loadTexts:
    cnsInpSrcAlarm.setDescription("This object indicates whether or not an alarm event is currently being reported on the input clock source.")
_CnsInpSrcAlarmInfo_Type = CiscoNetsyncAlarmInfo
_CnsInpSrcAlarmInfo_Object = MibTableColumn
cnsInpSrcAlarmInfo = _CnsInpSrcAlarmInfo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 3, 1, 17),
    _CnsInpSrcAlarmInfo_Type()
)
cnsInpSrcAlarmInfo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsInpSrcAlarmInfo.setStatus("current")
if mibBuilder.loadTexts:
    cnsInpSrcAlarmInfo.setDescription("This object indicates the alarm reasons of an input clock source if an alarm event is being reported on it.")
_CnsInpSrcFSW_Type = TruthValue
_CnsInpSrcFSW_Object = MibTableColumn
cnsInpSrcFSW = _CnsInpSrcFSW_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 3, 1, 18),
    _CnsInpSrcFSW_Type()
)
cnsInpSrcFSW.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsInpSrcFSW.setStatus("current")
if mibBuilder.loadTexts:
    cnsInpSrcFSW.setReference("ITU-T standard G.781 section 5.11.2.2")
if mibBuilder.loadTexts:
    cnsInpSrcFSW.setDescription("This object indicates the forced switching flag. Forced switching, as described in G.781, is used to override the currently selected synchronization source. The 'true' value indicates the currently selected clock source is a result of the forced switching. The 'false' value indicates the currently selected clock source is not a result of forced switching.")
_CnsInpSrcMSW_Type = TruthValue
_CnsInpSrcMSW_Object = MibTableColumn
cnsInpSrcMSW = _CnsInpSrcMSW_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 3, 1, 19),
    _CnsInpSrcMSW_Type()
)
cnsInpSrcMSW.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsInpSrcMSW.setStatus("current")
if mibBuilder.loadTexts:
    cnsInpSrcMSW.setReference("ITU-T standard G.781 section 5.11.2.3")
if mibBuilder.loadTexts:
    cnsInpSrcMSW.setDescription("This object indicates the manual switching flag. The 'true' value indicates the currently selected clock source is a result of the manual switching. The switch allows a user to select a synchronization source assuming it is enabled, not locked out, not in signal fail condition, and has a QL better than DNU in QL-enabled mode. A clock source is enabled when it occupies a row in cnsInputSourceTable. A clock source is not locked out when cnsInpSrcLockout contains the value 'false'. A clock source is not in signal failure condition when cnsInpSrcSignalFailure contains the value 'false'. The QL is identified in cnsInpSrcQualityLevel. In QL-enabled mode, a manual switch can be performed only to a source which has the highest available QL.")
_CnsExtOutputTable_Object = MibTable
cnsExtOutputTable = _CnsExtOutputTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 4)
)
if mibBuilder.loadTexts:
    cnsExtOutputTable.setStatus("current")
if mibBuilder.loadTexts:
    cnsExtOutputTable.setDescription("T4 external output table. This table contains a list of T4 external outputs. Each T4 external output is associated with clock source(s) to be found in cnsT4ClockSourceTable. The clock selection process considers all the available clock sources and select the T4 clock source based on the G.781 clock selection algorithm.")
_CnsExtOutputEntry_Object = MibTableRow
cnsExtOutputEntry = _CnsExtOutputEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 4, 1)
)
cnsExtOutputEntry.setIndexNames(
    (0, "CISCO-NETSYNC-MIB", "cnsExtOutListIndex"),
)
if mibBuilder.loadTexts:
    cnsExtOutputEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnsExtOutputEntry.setDescription("An entry is created in the table when a user adds a T4 external output in the configuration. A T4 external output configured input clock sources are defined in cnsT4ClockSourceTable. An entry is removed from the table when a user removes a T4 external output from the configuration.")


class _CnsExtOutListIndex_Type(Unsigned32):
    """Custom type cnsExtOutListIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CnsExtOutListIndex_Type.__name__ = "Unsigned32"
_CnsExtOutListIndex_Object = MibTableColumn
cnsExtOutListIndex = _CnsExtOutListIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 4, 1, 1),
    _CnsExtOutListIndex_Type()
)
cnsExtOutListIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnsExtOutListIndex.setStatus("current")
if mibBuilder.loadTexts:
    cnsExtOutListIndex.setDescription("An index that uniquely represents an entry in this table. This index is assigned arbitrarily by the clock selection process and may not be persistent across reboots.")


class _CnsExtOutSelNetsyncIndex_Type(Unsigned32):
    """Custom type cnsExtOutSelNetsyncIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CnsExtOutSelNetsyncIndex_Type.__name__ = "Unsigned32"
_CnsExtOutSelNetsyncIndex_Object = MibTableColumn
cnsExtOutSelNetsyncIndex = _CnsExtOutSelNetsyncIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 4, 1, 2),
    _CnsExtOutSelNetsyncIndex_Type()
)
cnsExtOutSelNetsyncIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsExtOutSelNetsyncIndex.setStatus("current")
if mibBuilder.loadTexts:
    cnsExtOutSelNetsyncIndex.setDescription("An index that uniquely represents the selected input clock source whose information is reported by a row in cnsT4ClockSourceTable. The index lists the value of cnsT4ClkSrcNetsyncIndex, which is the input clock source of the T4 external output selected by the G.781 clock selection process.")


class _CnsExtOutName_Type(SnmpAdminString):
    """Custom type cnsExtOutName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CnsExtOutName_Type.__name__ = "SnmpAdminString"
_CnsExtOutName_Object = MibTableColumn
cnsExtOutName = _CnsExtOutName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 4, 1, 3),
    _CnsExtOutName_Type()
)
cnsExtOutName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsExtOutName.setStatus("current")
if mibBuilder.loadTexts:
    cnsExtOutName.setDescription("This object indicates the name of a T4 external output.")
_CnsExtOutIntfType_Type = CiscoNetsyncIfType
_CnsExtOutIntfType_Object = MibTableColumn
cnsExtOutIntfType = _CnsExtOutIntfType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 4, 1, 4),
    _CnsExtOutIntfType_Type()
)
cnsExtOutIntfType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsExtOutIntfType.setStatus("current")
if mibBuilder.loadTexts:
    cnsExtOutIntfType.setDescription("This object indicates the interface type of the T4 external output.")
_CnsExtOutQualityLevel_Type = CiscoNetsyncQualityLevel
_CnsExtOutQualityLevel_Object = MibTableColumn
cnsExtOutQualityLevel = _CnsExtOutQualityLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 4, 1, 5),
    _CnsExtOutQualityLevel_Type()
)
cnsExtOutQualityLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsExtOutQualityLevel.setStatus("current")
if mibBuilder.loadTexts:
    cnsExtOutQualityLevel.setDescription("This object indicates the clock quality of the T4 external output.")


class _CnsExtOutPriority_Type(Unsigned32):
    """Custom type cnsExtOutPriority based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1024),
    )


_CnsExtOutPriority_Type.__name__ = "Unsigned32"
_CnsExtOutPriority_Object = MibTableColumn
cnsExtOutPriority = _CnsExtOutPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 4, 1, 6),
    _CnsExtOutPriority_Type()
)
cnsExtOutPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsExtOutPriority.setStatus("current")
if mibBuilder.loadTexts:
    cnsExtOutPriority.setReference("ITU-T standard G.781 section 5.10")
if mibBuilder.loadTexts:
    cnsExtOutPriority.setDescription("This object indicates the priority of the selected clock source for a T4 external output. A smaller value represents a higher priority.")
_CnsExtOutFSW_Type = TruthValue
_CnsExtOutFSW_Object = MibTableColumn
cnsExtOutFSW = _CnsExtOutFSW_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 4, 1, 7),
    _CnsExtOutFSW_Type()
)
cnsExtOutFSW.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsExtOutFSW.setStatus("current")
if mibBuilder.loadTexts:
    cnsExtOutFSW.setReference("ITU-T standard G.781 section 5.11.2.2")
if mibBuilder.loadTexts:
    cnsExtOutFSW.setDescription("This object indicates the forced switching flag. Forced switching, as described in G.781, is used to override the currently selected synchronization source, The T4 selected synchronization source is identified by cnsExtOutSelNetsyncIndex, which contains the index to the clock source in cnsT4ClockSourceTable. The 'true' value indicates the currently selected T4 clock source is a result of the forced switching. The 'false' value indicates the currently selected T4 clock source is not a result of forced switching.")
_CnsExtOutMSW_Type = TruthValue
_CnsExtOutMSW_Object = MibTableColumn
cnsExtOutMSW = _CnsExtOutMSW_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 4, 1, 8),
    _CnsExtOutMSW_Type()
)
cnsExtOutMSW.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsExtOutMSW.setStatus("current")
if mibBuilder.loadTexts:
    cnsExtOutMSW.setReference("ITU-T standard G.781 section 5.11.2.3")
if mibBuilder.loadTexts:
    cnsExtOutMSW.setDescription("This object indicates the manual switching flag. The 'true' value indicates the currently selected T4 clock source is a result of the manual switch command. The command allows a user to select a synchronization source assuming it is enabled, not locked out, not in signal fail condition, and has a QL better than DNU in QL-enabled mode. A clock source is enabled when it occupies in row in cnsT4ClockSourceTable. A clock source is not locked out when cnsT4ClkSrcLockout contains the value 'false'. A clock source is not in signal failure condition when cnsT4ClkSrcSignalFailure contains the value 'false'. The QL is identified in cnsT4ClkSrcQualityLevel. In QL-enabled mode, a manual switch can be performed only to a source which has the highest available QL.")
_CnsExtOutSquelch_Type = TruthValue
_CnsExtOutSquelch_Object = MibTableColumn
cnsExtOutSquelch = _CnsExtOutSquelch_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 4, 1, 9),
    _CnsExtOutSquelch_Type()
)
cnsExtOutSquelch.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsExtOutSquelch.setStatus("current")
if mibBuilder.loadTexts:
    cnsExtOutSquelch.setReference("ITU-T standard G.781 section 5.4.1.4")
if mibBuilder.loadTexts:
    cnsExtOutSquelch.setDescription("This object indicates whether or not a T4 external output is squelched. Squelching is a sychronization function defined to prevent transmission of a timing signal with a quality that is lower than the quality of the clock in the receiving networks element or SASE. It is also used for the prevention of timing loops.")
_CnsT4ClockSourceTable_Object = MibTable
cnsT4ClockSourceTable = _CnsT4ClockSourceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 5)
)
if mibBuilder.loadTexts:
    cnsT4ClockSourceTable.setStatus("current")
if mibBuilder.loadTexts:
    cnsT4ClockSourceTable.setDescription("T4 clock source table. This table contains a list of input sources for a specific T4 external output. An entry shall be added to cnsExtOutputTable first. Then clock sources shall be added in this table for the selection process to select the appropriate T4 clock source.")
_CnsT4ClockSourceEntry_Object = MibTableRow
cnsT4ClockSourceEntry = _CnsT4ClockSourceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 5, 1)
)
cnsT4ClockSourceEntry.setIndexNames(
    (0, "CISCO-NETSYNC-MIB", "cnsExtOutListIndex"),
    (0, "CISCO-NETSYNC-MIB", "cnsT4ClkSrcNetsyncIndex"),
)
if mibBuilder.loadTexts:
    cnsT4ClockSourceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnsT4ClockSourceEntry.setDescription("An entry is created in the table when a user adds a clock source to a T4 external output in the configuration. The T4 external output is defined in the T4 external output table. An entry is removed in the table when a user removes a T4 clock source from the configuration.")


class _CnsT4ClkSrcNetsyncIndex_Type(Unsigned32):
    """Custom type cnsT4ClkSrcNetsyncIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CnsT4ClkSrcNetsyncIndex_Type.__name__ = "Unsigned32"
_CnsT4ClkSrcNetsyncIndex_Object = MibTableColumn
cnsT4ClkSrcNetsyncIndex = _CnsT4ClkSrcNetsyncIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 5, 1, 1),
    _CnsT4ClkSrcNetsyncIndex_Type()
)
cnsT4ClkSrcNetsyncIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnsT4ClkSrcNetsyncIndex.setStatus("current")
if mibBuilder.loadTexts:
    cnsT4ClkSrcNetsyncIndex.setDescription("An index that uniquely represents an entry in this table. This index is assigned arbitrarily by the clock selection process and may not be persistent across reboots.")


class _CnsT4ClkSrcName_Type(SnmpAdminString):
    """Custom type cnsT4ClkSrcName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CnsT4ClkSrcName_Type.__name__ = "SnmpAdminString"
_CnsT4ClkSrcName_Object = MibTableColumn
cnsT4ClkSrcName = _CnsT4ClkSrcName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 5, 1, 2),
    _CnsT4ClkSrcName_Type()
)
cnsT4ClkSrcName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsT4ClkSrcName.setStatus("current")
if mibBuilder.loadTexts:
    cnsT4ClkSrcName.setDescription("This object indicates the name of a input clock source configured for the T4 clock selection.")
_CnsT4ClkSrcIntfType_Type = CiscoNetsyncIfType
_CnsT4ClkSrcIntfType_Object = MibTableColumn
cnsT4ClkSrcIntfType = _CnsT4ClkSrcIntfType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 5, 1, 3),
    _CnsT4ClkSrcIntfType_Type()
)
cnsT4ClkSrcIntfType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsT4ClkSrcIntfType.setStatus("current")
if mibBuilder.loadTexts:
    cnsT4ClkSrcIntfType.setDescription("This object indicates the type of an input clock source configured for the T4 clock selection.")


class _CnsT4ClkSrcPriority_Type(Unsigned32):
    """Custom type cnsT4ClkSrcPriority based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1024),
    )


_CnsT4ClkSrcPriority_Type.__name__ = "Unsigned32"
_CnsT4ClkSrcPriority_Object = MibTableColumn
cnsT4ClkSrcPriority = _CnsT4ClkSrcPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 5, 1, 4),
    _CnsT4ClkSrcPriority_Type()
)
cnsT4ClkSrcPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsT4ClkSrcPriority.setStatus("current")
if mibBuilder.loadTexts:
    cnsT4ClkSrcPriority.setReference("ITU-T standard G.781 section 5.10")
if mibBuilder.loadTexts:
    cnsT4ClkSrcPriority.setDescription("This object indicates the priority of an input clock source configured for the T4 clock selection. A smaller value represents a higher priority.")
_CnsT4ClkSrcESMCCap_Type = CiscoNetsyncESMCCap
_CnsT4ClkSrcESMCCap_Object = MibTableColumn
cnsT4ClkSrcESMCCap = _CnsT4ClkSrcESMCCap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 5, 1, 5),
    _CnsT4ClkSrcESMCCap_Type()
)
cnsT4ClkSrcESMCCap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsT4ClkSrcESMCCap.setStatus("current")
if mibBuilder.loadTexts:
    cnsT4ClkSrcESMCCap.setDescription("This object indicates the ESMC capability of an input clock source configured for the T4 clock selection. This is applicable only to Synchronous Ethernet input clock source identified by cnsT4ClkSrcIntfType 'netsyncIfTypeEthernet'.")
_CnsT4ClkSrcSSMCap_Type = CiscoNetsyncSSMCap
_CnsT4ClkSrcSSMCap_Object = MibTableColumn
cnsT4ClkSrcSSMCap = _CnsT4ClkSrcSSMCap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 5, 1, 6),
    _CnsT4ClkSrcSSMCap_Type()
)
cnsT4ClkSrcSSMCap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsT4ClkSrcSSMCap.setStatus("current")
if mibBuilder.loadTexts:
    cnsT4ClkSrcSSMCap.setDescription("This object indicates the SSM capability of an input clock source configured for the T4 clock selection. This is applicable only to any synchronous interface clock source except SyncE interface, which is identified by cnsT4ClkSrcIntfType 'netsyncIfTypeEthernet'.")
_CnsT4ClkSrcQualityLevelTxCfg_Type = CiscoNetsyncQualityLevel
_CnsT4ClkSrcQualityLevelTxCfg_Object = MibTableColumn
cnsT4ClkSrcQualityLevelTxCfg = _CnsT4ClkSrcQualityLevelTxCfg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 5, 1, 7),
    _CnsT4ClkSrcQualityLevelTxCfg_Type()
)
cnsT4ClkSrcQualityLevelTxCfg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsT4ClkSrcQualityLevelTxCfg.setStatus("current")
if mibBuilder.loadTexts:
    cnsT4ClkSrcQualityLevelTxCfg.setDescription("This object indicates the configured transmit clock quality level of a T4 input clock source.")
_CnsT4ClkSrcQualityLevelRxCfg_Type = CiscoNetsyncQualityLevel
_CnsT4ClkSrcQualityLevelRxCfg_Object = MibTableColumn
cnsT4ClkSrcQualityLevelRxCfg = _CnsT4ClkSrcQualityLevelRxCfg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 5, 1, 8),
    _CnsT4ClkSrcQualityLevelRxCfg_Type()
)
cnsT4ClkSrcQualityLevelRxCfg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsT4ClkSrcQualityLevelRxCfg.setStatus("current")
if mibBuilder.loadTexts:
    cnsT4ClkSrcQualityLevelRxCfg.setDescription("This object indicates the configured receive clock quality level of a T4 input clock source.")
_CnsT4ClkSrcQualityLevelTx_Type = CiscoNetsyncQualityLevel
_CnsT4ClkSrcQualityLevelTx_Object = MibTableColumn
cnsT4ClkSrcQualityLevelTx = _CnsT4ClkSrcQualityLevelTx_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 5, 1, 9),
    _CnsT4ClkSrcQualityLevelTx_Type()
)
cnsT4ClkSrcQualityLevelTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsT4ClkSrcQualityLevelTx.setStatus("current")
if mibBuilder.loadTexts:
    cnsT4ClkSrcQualityLevelTx.setDescription("This object indicates the most recent clock quality level transmitted on the T4 input clock source.")
_CnsT4ClkSrcQualityLevelRx_Type = CiscoNetsyncQualityLevel
_CnsT4ClkSrcQualityLevelRx_Object = MibTableColumn
cnsT4ClkSrcQualityLevelRx = _CnsT4ClkSrcQualityLevelRx_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 5, 1, 10),
    _CnsT4ClkSrcQualityLevelRx_Type()
)
cnsT4ClkSrcQualityLevelRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsT4ClkSrcQualityLevelRx.setStatus("current")
if mibBuilder.loadTexts:
    cnsT4ClkSrcQualityLevelRx.setDescription("This object indicates the last clock quality level received on the T4 input clock source.")
_CnsT4ClkSrcQualityLevel_Type = CiscoNetsyncQualityLevel
_CnsT4ClkSrcQualityLevel_Object = MibTableColumn
cnsT4ClkSrcQualityLevel = _CnsT4ClkSrcQualityLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 5, 1, 11),
    _CnsT4ClkSrcQualityLevel_Type()
)
cnsT4ClkSrcQualityLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsT4ClkSrcQualityLevel.setStatus("current")
if mibBuilder.loadTexts:
    cnsT4ClkSrcQualityLevel.setDescription("This object indicates the current clock quality level of the T4 input clock source. This is the effective quality which is derived from three values: 1) most recent clock quality level received, 2) forced clock quality level (entered via configuration) 3) overridden clock quality level as a result of line protocol down, signal failure, or alarms.")


class _CnsT4ClkSrcHoldoffTime_Type(Unsigned32):
    """Custom type cnsT4ClkSrcHoldoffTime based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CnsT4ClkSrcHoldoffTime_Type.__name__ = "Unsigned32"
_CnsT4ClkSrcHoldoffTime_Object = MibTableColumn
cnsT4ClkSrcHoldoffTime = _CnsT4ClkSrcHoldoffTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 5, 1, 12),
    _CnsT4ClkSrcHoldoffTime_Type()
)
cnsT4ClkSrcHoldoffTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsT4ClkSrcHoldoffTime.setStatus("current")
if mibBuilder.loadTexts:
    cnsT4ClkSrcHoldoffTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cnsT4ClkSrcHoldoffTime.setReference("ITU-T standard G.781 section 5.8")
if mibBuilder.loadTexts:
    cnsT4ClkSrcHoldoffTime.setDescription("This object indicates the hold-off time value of a T4 input clock source. The hold-off time prevents short activation of signal failure is passed to the selection process. When a signal failure event is reported on a clock source, it waits the duration of the hold-off time before declaring signal failure on the clock source.")


class _CnsT4ClkSrcWtrTime_Type(Unsigned32):
    """Custom type cnsT4ClkSrcWtrTime based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CnsT4ClkSrcWtrTime_Type.__name__ = "Unsigned32"
_CnsT4ClkSrcWtrTime_Object = MibTableColumn
cnsT4ClkSrcWtrTime = _CnsT4ClkSrcWtrTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 5, 1, 13),
    _CnsT4ClkSrcWtrTime_Type()
)
cnsT4ClkSrcWtrTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsT4ClkSrcWtrTime.setStatus("current")
if mibBuilder.loadTexts:
    cnsT4ClkSrcWtrTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cnsT4ClkSrcWtrTime.setReference("ITU-T standard G.781 section 5.9")
if mibBuilder.loadTexts:
    cnsT4ClkSrcWtrTime.setDescription("This object indicates the wait-to-restore time value of a T4 input clock source. The wait-to-restore time ensures that a previous failed synchronization source is only again considered as available by the selection process if it is fault-free for a certain time. When a signal failure condition is cleared on a clock source, it waits the duration of the wait-to-restore time before clearing the signal failure status on the clock source.")
_CnsT4ClkSrcLockout_Type = TruthValue
_CnsT4ClkSrcLockout_Object = MibTableColumn
cnsT4ClkSrcLockout = _CnsT4ClkSrcLockout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 5, 1, 14),
    _CnsT4ClkSrcLockout_Type()
)
cnsT4ClkSrcLockout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsT4ClkSrcLockout.setStatus("current")
if mibBuilder.loadTexts:
    cnsT4ClkSrcLockout.setReference("ITU-T standard G.781 section 5.11.1")
if mibBuilder.loadTexts:
    cnsT4ClkSrcLockout.setDescription("This object indicates whether or not the lockout command has been applied on a T4 clock source. The 'true' value means the clock source is not considered by the selection process.")
_CnsT4ClkSrcSignalFailure_Type = TruthValue
_CnsT4ClkSrcSignalFailure_Object = MibTableColumn
cnsT4ClkSrcSignalFailure = _CnsT4ClkSrcSignalFailure_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 5, 1, 15),
    _CnsT4ClkSrcSignalFailure_Type()
)
cnsT4ClkSrcSignalFailure.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsT4ClkSrcSignalFailure.setStatus("current")
if mibBuilder.loadTexts:
    cnsT4ClkSrcSignalFailure.setReference("ITU-T standard G.781 section 5.7")
if mibBuilder.loadTexts:
    cnsT4ClkSrcSignalFailure.setDescription("This object indicates whether or not a signal failure event is currently being reported on the T4 input clock source.")
_CnsT4ClkSrcAlarm_Type = TruthValue
_CnsT4ClkSrcAlarm_Object = MibTableColumn
cnsT4ClkSrcAlarm = _CnsT4ClkSrcAlarm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 5, 1, 16),
    _CnsT4ClkSrcAlarm_Type()
)
cnsT4ClkSrcAlarm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsT4ClkSrcAlarm.setStatus("current")
if mibBuilder.loadTexts:
    cnsT4ClkSrcAlarm.setDescription("This object indicates whether or not an alarm event is currently being reported on the T4 input clock source.")
_CnsT4ClkSrcAlarmInfo_Type = CiscoNetsyncAlarmInfo
_CnsT4ClkSrcAlarmInfo_Object = MibTableColumn
cnsT4ClkSrcAlarmInfo = _CnsT4ClkSrcAlarmInfo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 5, 1, 17),
    _CnsT4ClkSrcAlarmInfo_Type()
)
cnsT4ClkSrcAlarmInfo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsT4ClkSrcAlarmInfo.setStatus("current")
if mibBuilder.loadTexts:
    cnsT4ClkSrcAlarmInfo.setDescription("This object indicates the alarm reasons of a T4 input clock source if an alarm event is being reported on the clock source.")
_CnsT4ClkSrcFSW_Type = TruthValue
_CnsT4ClkSrcFSW_Object = MibTableColumn
cnsT4ClkSrcFSW = _CnsT4ClkSrcFSW_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 5, 1, 18),
    _CnsT4ClkSrcFSW_Type()
)
cnsT4ClkSrcFSW.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsT4ClkSrcFSW.setStatus("current")
if mibBuilder.loadTexts:
    cnsT4ClkSrcFSW.setReference("ITU-T standard G.781 section 5.11.2.2")
if mibBuilder.loadTexts:
    cnsT4ClkSrcFSW.setDescription("This object indicates the forced switching flag. Forced switching, as described in G.781, is used to override the currently selected synchronization source. The 'true' value indicates the currently selected T4 clock source is a result of the forced switching. The 'false' value indicates the currently selected T4 clock source is not a result of forced switching.")
_CnsT4ClkSrcMSW_Type = TruthValue
_CnsT4ClkSrcMSW_Object = MibTableColumn
cnsT4ClkSrcMSW = _CnsT4ClkSrcMSW_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 1, 5, 1, 19),
    _CnsT4ClkSrcMSW_Type()
)
cnsT4ClkSrcMSW.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnsT4ClkSrcMSW.setStatus("current")
if mibBuilder.loadTexts:
    cnsT4ClkSrcMSW.setReference("ITU-T standard G.781 section 5.11.2.3")
if mibBuilder.loadTexts:
    cnsT4ClkSrcMSW.setDescription("This object indicates the manual switching flag. The 'true' value indicates the currently selected T4 clock source is a result of the manual switching. The switch allows a user to select a synchronization source assuming it is enabled, not locked out, not in signal fail condition, and has a QL better than DNU in QL-enabled mode. A clock source is enabled when it occupies a row in cnsT4ClockSourceTable. A clock source is not locked out when cnsT4ClkSrcLockout contains the value 'false'. A clock source is not in signal failure condition when cnsT4ClkSrcSignalFailure contains the value 'false'. The QL is identified in cnsT4ClkSrcQualityLevel. In QL-enabled mode, a manual switch can be performed only to a source which has the highest available QL.")
_CnsNotifObjects_ObjectIdentity = ObjectIdentity
cnsNotifObjects = _CnsNotifObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 2)
)
_CnsInpSrcFailClear_Type = TruthValue
_CnsInpSrcFailClear_Object = MibScalar
cnsInpSrcFailClear = _CnsInpSrcFailClear_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 2, 1),
    _CnsInpSrcFailClear_Type()
)
cnsInpSrcFailClear.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cnsInpSrcFailClear.setStatus("current")
if mibBuilder.loadTexts:
    cnsInpSrcFailClear.setDescription("This object indicates the clear status of a signal failure event. A value of 'true' means a signal failure event reported on a clock source has been cleared. A value of 'false' means a signal event has been reported on a clock source.")
_CnsInpSrcAlarmClear_Type = TruthValue
_CnsInpSrcAlarmClear_Object = MibScalar
cnsInpSrcAlarmClear = _CnsInpSrcAlarmClear_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 2, 2),
    _CnsInpSrcAlarmClear_Type()
)
cnsInpSrcAlarmClear.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cnsInpSrcAlarmClear.setStatus("current")
if mibBuilder.loadTexts:
    cnsInpSrcAlarmClear.setDescription("This object indicates the clear status of an alarm event. A value of 'true' means an alarm event reported on a clock source has been cleared. A value of 'false' means an alarm event has been reported on a clock source.")
_CiscoNetsyncMIBNotifControl_ObjectIdentity = ObjectIdentity
ciscoNetsyncMIBNotifControl = _CiscoNetsyncMIBNotifControl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 3)
)


class _CnsMIBEnableStatusNotification_Type(TruthValue):
    """Custom type cnsMIBEnableStatusNotification based on TruthValue"""
    defaultValue = 2


_CnsMIBEnableStatusNotification_Type.__name__ = "TruthValue"
_CnsMIBEnableStatusNotification_Object = MibScalar
cnsMIBEnableStatusNotification = _CnsMIBEnableStatusNotification_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 1, 3, 1),
    _CnsMIBEnableStatusNotification_Type()
)
cnsMIBEnableStatusNotification.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnsMIBEnableStatusNotification.setStatus("current")
if mibBuilder.loadTexts:
    cnsMIBEnableStatusNotification.setDescription("A control object to enable/disable ciscoNetsyncSelectedT0Clock, ciscoNetsyncSelectedT4Clock, ciscoNetsyncInputSignalFailureStatus, ciscoNetsyncInputAlarmStatus notifications at the system level. This object should hold any of the below values. true - The notif is enabled globally for the system false- The notif is disabled globally for the system")
_CiscoNetsyncMIBConform_ObjectIdentity = ObjectIdentity
ciscoNetsyncMIBConform = _CiscoNetsyncMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 2)
)
_CiscoNetsyncMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoNetsyncMIBCompliances = _CiscoNetsyncMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 2, 1)
)
_CiscoNetsyncMIBGroups_ObjectIdentity = ObjectIdentity
ciscoNetsyncMIBGroups = _CiscoNetsyncMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 2, 2)
)

# Managed Objects groups

cnsClkSelGlobalObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 2, 2, 1)
)
cnsClkSelGlobalObjectGroup.setObjects(
      *(("CISCO-NETSYNC-MIB", "cnsClkSelGlobProcessMode"),
        ("CISCO-NETSYNC-MIB", "cnsClkSelGlobClockMode"),
        ("CISCO-NETSYNC-MIB", "cnsClkSelGlobNetsyncEnable"),
        ("CISCO-NETSYNC-MIB", "cnsClkSelGlobRevertiveMode"),
        ("CISCO-NETSYNC-MIB", "cnsClkSelGlobESMCMode"),
        ("CISCO-NETSYNC-MIB", "cnsClkSelGlobEECOption"),
        ("CISCO-NETSYNC-MIB", "cnsClkSelGlobNetworkOption"),
        ("CISCO-NETSYNC-MIB", "cnsClkSelGlobHoldoffTime"),
        ("CISCO-NETSYNC-MIB", "cnsClkSelGlobWtrTime"),
        ("CISCO-NETSYNC-MIB", "cnsClkSelGlobNofSources"),
        ("CISCO-NETSYNC-MIB", "cnsClkSelGlobLastHoldoverSeconds"),
        ("CISCO-NETSYNC-MIB", "cnsClkSelGlobCurrHoldoverSeconds"))
)
if mibBuilder.loadTexts:
    cnsClkSelGlobalObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    cnsClkSelGlobalObjectGroup.setDescription("This group contains all objects referenced by the G.781 clock selection process table.")

cnsSelectedInputSourceObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 2, 2, 2)
)
cnsSelectedInputSourceObjectGroup.setObjects(
      *(("CISCO-NETSYNC-MIB", "cnsSelInpSrcName"),
        ("CISCO-NETSYNC-MIB", "cnsSelInpSrcQualityLevel"),
        ("CISCO-NETSYNC-MIB", "cnsSelInpSrcTimestamp"),
        ("CISCO-NETSYNC-MIB", "cnsSelInpSrcFSW"),
        ("CISCO-NETSYNC-MIB", "cnsSelInpSrcMSW"),
        ("CISCO-NETSYNC-MIB", "cnsSelInpSrcIntfType"),
        ("CISCO-NETSYNC-MIB", "cnsSelInpSrcPriority"))
)
if mibBuilder.loadTexts:
    cnsSelectedInputSourceObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    cnsSelectedInputSourceObjectGroup.setDescription("This group contains all objects referenced by cnsSelectedInputSourceTable.")

cnsInputSourceObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 2, 2, 3)
)
cnsInputSourceObjectGroup.setObjects(
      *(("CISCO-NETSYNC-MIB", "cnsInpSrcName"),
        ("CISCO-NETSYNC-MIB", "cnsInpSrcIntfType"),
        ("CISCO-NETSYNC-MIB", "cnsInpSrcPriority"),
        ("CISCO-NETSYNC-MIB", "cnsInpSrcESMCCap"),
        ("CISCO-NETSYNC-MIB", "cnsInpSrcSSMCap"),
        ("CISCO-NETSYNC-MIB", "cnsInpSrcQualityLevelTxCfg"),
        ("CISCO-NETSYNC-MIB", "cnsInpSrcQualityLevelRxCfg"),
        ("CISCO-NETSYNC-MIB", "cnsInpSrcQualityLevelTx"),
        ("CISCO-NETSYNC-MIB", "cnsInpSrcQualityLevelRx"),
        ("CISCO-NETSYNC-MIB", "cnsInpSrcQualityLevel"),
        ("CISCO-NETSYNC-MIB", "cnsInpSrcHoldoffTime"),
        ("CISCO-NETSYNC-MIB", "cnsInpSrcWtrTime"),
        ("CISCO-NETSYNC-MIB", "cnsInpSrcLockout"),
        ("CISCO-NETSYNC-MIB", "cnsInpSrcSignalFailure"),
        ("CISCO-NETSYNC-MIB", "cnsInpSrcAlarm"),
        ("CISCO-NETSYNC-MIB", "cnsInpSrcAlarmInfo"),
        ("CISCO-NETSYNC-MIB", "cnsInpSrcFSW"),
        ("CISCO-NETSYNC-MIB", "cnsInpSrcMSW"),
        ("CISCO-NETSYNC-MIB", "cnsInpSrcAlarmClear"),
        ("CISCO-NETSYNC-MIB", "cnsInpSrcFailClear"))
)
if mibBuilder.loadTexts:
    cnsInputSourceObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    cnsInputSourceObjectGroup.setDescription("This group contains all objects referenced by cnsInputSourceTable.")

cnsExtOutputObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 2, 2, 4)
)
cnsExtOutputObjectGroup.setObjects(
      *(("CISCO-NETSYNC-MIB", "cnsExtOutName"),
        ("CISCO-NETSYNC-MIB", "cnsExtOutSelNetsyncIndex"),
        ("CISCO-NETSYNC-MIB", "cnsExtOutIntfType"),
        ("CISCO-NETSYNC-MIB", "cnsExtOutQualityLevel"),
        ("CISCO-NETSYNC-MIB", "cnsExtOutPriority"),
        ("CISCO-NETSYNC-MIB", "cnsExtOutFSW"),
        ("CISCO-NETSYNC-MIB", "cnsExtOutMSW"),
        ("CISCO-NETSYNC-MIB", "cnsExtOutSquelch"))
)
if mibBuilder.loadTexts:
    cnsExtOutputObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    cnsExtOutputObjectGroup.setDescription("This group contains all objects referenced by cnsExtOutputTable.")

cnsT4ClkSrcObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 2, 2, 5)
)
cnsT4ClkSrcObjectGroup.setObjects(
      *(("CISCO-NETSYNC-MIB", "cnsT4ClkSrcName"),
        ("CISCO-NETSYNC-MIB", "cnsT4ClkSrcIntfType"),
        ("CISCO-NETSYNC-MIB", "cnsT4ClkSrcPriority"),
        ("CISCO-NETSYNC-MIB", "cnsT4ClkSrcESMCCap"),
        ("CISCO-NETSYNC-MIB", "cnsT4ClkSrcSSMCap"),
        ("CISCO-NETSYNC-MIB", "cnsT4ClkSrcQualityLevelTxCfg"),
        ("CISCO-NETSYNC-MIB", "cnsT4ClkSrcQualityLevelRxCfg"),
        ("CISCO-NETSYNC-MIB", "cnsT4ClkSrcQualityLevelTx"),
        ("CISCO-NETSYNC-MIB", "cnsT4ClkSrcQualityLevelRx"),
        ("CISCO-NETSYNC-MIB", "cnsT4ClkSrcQualityLevel"),
        ("CISCO-NETSYNC-MIB", "cnsT4ClkSrcHoldoffTime"),
        ("CISCO-NETSYNC-MIB", "cnsT4ClkSrcWtrTime"),
        ("CISCO-NETSYNC-MIB", "cnsT4ClkSrcLockout"),
        ("CISCO-NETSYNC-MIB", "cnsT4ClkSrcSignalFailure"),
        ("CISCO-NETSYNC-MIB", "cnsT4ClkSrcAlarm"),
        ("CISCO-NETSYNC-MIB", "cnsT4ClkSrcAlarmInfo"),
        ("CISCO-NETSYNC-MIB", "cnsT4ClkSrcFSW"),
        ("CISCO-NETSYNC-MIB", "cnsT4ClkSrcMSW"))
)
if mibBuilder.loadTexts:
    cnsT4ClkSrcObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    cnsT4ClkSrcObjectGroup.setDescription("This group contains all objects referenced by cnsT4ClockSourceTable.")

cnsMIBNotifEnablesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 2, 2, 6)
)
cnsMIBNotifEnablesGroup.setObjects(
    ("CISCO-NETSYNC-MIB", "cnsMIBEnableStatusNotification")
)
if mibBuilder.loadTexts:
    cnsMIBNotifEnablesGroup.setStatus("current")
if mibBuilder.loadTexts:
    cnsMIBNotifEnablesGroup.setDescription("The collection of objects which are used to enable notification. ")


# Notification objects

ciscoNetsyncSelectedT0Clock = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 0, 1)
)
ciscoNetsyncSelectedT0Clock.setObjects(
      *(("CISCO-NETSYNC-MIB", "cnsSelInpSrcName"),
        ("CISCO-NETSYNC-MIB", "cnsSelInpSrcIntfType"),
        ("CISCO-NETSYNC-MIB", "cnsSelInpSrcQualityLevel"),
        ("CISCO-NETSYNC-MIB", "cnsSelInpSrcPriority"))
)
if mibBuilder.loadTexts:
    ciscoNetsyncSelectedT0Clock.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNetsyncSelectedT0Clock.setDescription("T0 clock selection notification. This notification is generated when one of the following conditions is met: - A new clock source is selected by the T0 clock selection. - The clock quality of a T0 selected clock source is changed. - The configured priority of a T0 selected clock source is changed. ")

ciscoNetsyncSelectedT4Clock = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 0, 2)
)
ciscoNetsyncSelectedT4Clock.setObjects(
      *(("CISCO-NETSYNC-MIB", "cnsExtOutName"),
        ("CISCO-NETSYNC-MIB", "cnsT4ClkSrcName"),
        ("CISCO-NETSYNC-MIB", "cnsT4ClkSrcIntfType"),
        ("CISCO-NETSYNC-MIB", "cnsT4ClkSrcQualityLevel"),
        ("CISCO-NETSYNC-MIB", "cnsT4ClkSrcPriority"))
)
if mibBuilder.loadTexts:
    ciscoNetsyncSelectedT4Clock.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNetsyncSelectedT4Clock.setDescription("T4 clock selection notification. This notification is generated when one of the following conditions is met: - A new clock source is selected by the T4 clock selection. - The clock quality of a T4 selected clock source is changed. - The configured priority of a T4 selected clock source is changed. ")

ciscoNetsyncInputSignalFailureStatus = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 0, 3)
)
ciscoNetsyncInputSignalFailureStatus.setObjects(
      *(("CISCO-NETSYNC-MIB", "cnsInpSrcName"),
        ("CISCO-NETSYNC-MIB", "cnsInpSrcIntfType"),
        ("CISCO-NETSYNC-MIB", "cnsInpSrcFailClear"))
)
if mibBuilder.loadTexts:
    ciscoNetsyncInputSignalFailureStatus.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNetsyncInputSignalFailureStatus.setDescription("Input clock source signal failure notification. This notification is generated when a signal failure event is reported on an input clock source. One of the conditions a signal failure event could be due to interface shutdown.")

ciscoNetsyncInputAlarmStatus = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 0, 4)
)
ciscoNetsyncInputAlarmStatus.setObjects(
      *(("CISCO-NETSYNC-MIB", "cnsInpSrcName"),
        ("CISCO-NETSYNC-MIB", "cnsInpSrcIntfType"),
        ("CISCO-NETSYNC-MIB", "cnsInpSrcAlarmInfo"),
        ("CISCO-NETSYNC-MIB", "cnsInpSrcAlarmClear"))
)
if mibBuilder.loadTexts:
    ciscoNetsyncInputAlarmStatus.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNetsyncInputAlarmStatus.setDescription("Input clock source alarm notification. This notification is generated when an alarm event is reported on an input clock source.")


# Notifications groups

ciscoNetsyncMIBNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 2, 2, 7)
)
ciscoNetsyncMIBNotificationGroup.setObjects(
      *(("CISCO-NETSYNC-MIB", "ciscoNetsyncSelectedT0Clock"),
        ("CISCO-NETSYNC-MIB", "ciscoNetsyncSelectedT4Clock"),
        ("CISCO-NETSYNC-MIB", "ciscoNetsyncInputSignalFailureStatus"),
        ("CISCO-NETSYNC-MIB", "ciscoNetsyncInputAlarmStatus"))
)
if mibBuilder.loadTexts:
    ciscoNetsyncMIBNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNetsyncMIBNotificationGroup.setDescription("The is the netsync notification group.")


# Agent capabilities


# Module compliance

ciscoNetsyncMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 761, 2, 1, 1)
)
ciscoNetsyncMIBCompliance.setObjects(
      *(("CISCO-NETSYNC-MIB", "cnsClkSelGlobalObjectGroup"),
        ("CISCO-NETSYNC-MIB", "cnsSelectedInputSourceObjectGroup"),
        ("CISCO-NETSYNC-MIB", "cnsInputSourceObjectGroup"),
        ("CISCO-NETSYNC-MIB", "cnsExtOutputObjectGroup"),
        ("CISCO-NETSYNC-MIB", "cnsT4ClkSrcObjectGroup"),
        ("CISCO-NETSYNC-MIB", "ciscoNetsyncMIBNotificationGroup"),
        ("CISCO-NETSYNC-MIB", "cnsMIBNotifEnablesGroup"))
)
if mibBuilder.loadTexts:
    ciscoNetsyncMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNetsyncMIBCompliance.setDescription("This is a default module-compliance containing default object groups.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-NETSYNC-MIB",
    **{"CiscoNetsyncIfType": CiscoNetsyncIfType,
       "CiscoNetsyncNetworkOption": CiscoNetsyncNetworkOption,
       "CiscoNetsyncEECOption": CiscoNetsyncEECOption,
       "CiscoNetsyncQLMode": CiscoNetsyncQLMode,
       "CiscoNetsyncClockMode": CiscoNetsyncClockMode,
       "CiscoNetsyncQualityLevel": CiscoNetsyncQualityLevel,
       "CiscoNetsyncSSMCap": CiscoNetsyncSSMCap,
       "CiscoNetsyncESMCCap": CiscoNetsyncESMCCap,
       "CiscoNetsyncAlarmInfo": CiscoNetsyncAlarmInfo,
       "ciscoNetsyncMIB": ciscoNetsyncMIB,
       "ciscoNetsyncMIBNotifs": ciscoNetsyncMIBNotifs,
       "ciscoNetsyncSelectedT0Clock": ciscoNetsyncSelectedT0Clock,
       "ciscoNetsyncSelectedT4Clock": ciscoNetsyncSelectedT4Clock,
       "ciscoNetsyncInputSignalFailureStatus": ciscoNetsyncInputSignalFailureStatus,
       "ciscoNetsyncInputAlarmStatus": ciscoNetsyncInputAlarmStatus,
       "ciscoNetsyncMIBObjects": ciscoNetsyncMIBObjects,
       "ciscoNetsyncMIBTables": ciscoNetsyncMIBTables,
       "cnsClkSelGlobalTable": cnsClkSelGlobalTable,
       "cnsClkSelGlobalEntry": cnsClkSelGlobalEntry,
       "cnsClkSelGloProcIndex": cnsClkSelGloProcIndex,
       "cnsClkSelGlobProcessMode": cnsClkSelGlobProcessMode,
       "cnsClkSelGlobClockMode": cnsClkSelGlobClockMode,
       "cnsClkSelGlobNetsyncEnable": cnsClkSelGlobNetsyncEnable,
       "cnsClkSelGlobRevertiveMode": cnsClkSelGlobRevertiveMode,
       "cnsClkSelGlobESMCMode": cnsClkSelGlobESMCMode,
       "cnsClkSelGlobEECOption": cnsClkSelGlobEECOption,
       "cnsClkSelGlobNetworkOption": cnsClkSelGlobNetworkOption,
       "cnsClkSelGlobHoldoffTime": cnsClkSelGlobHoldoffTime,
       "cnsClkSelGlobWtrTime": cnsClkSelGlobWtrTime,
       "cnsClkSelGlobNofSources": cnsClkSelGlobNofSources,
       "cnsClkSelGlobLastHoldoverSeconds": cnsClkSelGlobLastHoldoverSeconds,
       "cnsClkSelGlobCurrHoldoverSeconds": cnsClkSelGlobCurrHoldoverSeconds,
       "cnsSelectedInputSourceTable": cnsSelectedInputSourceTable,
       "cnsSelectedInputSourceEntry": cnsSelectedInputSourceEntry,
       "cnsSelInpSrcNetsyncIndex": cnsSelInpSrcNetsyncIndex,
       "cnsSelInpSrcName": cnsSelInpSrcName,
       "cnsSelInpSrcIntfType": cnsSelInpSrcIntfType,
       "cnsSelInpSrcQualityLevel": cnsSelInpSrcQualityLevel,
       "cnsSelInpSrcPriority": cnsSelInpSrcPriority,
       "cnsSelInpSrcTimestamp": cnsSelInpSrcTimestamp,
       "cnsSelInpSrcFSW": cnsSelInpSrcFSW,
       "cnsSelInpSrcMSW": cnsSelInpSrcMSW,
       "cnsInputSourceTable": cnsInputSourceTable,
       "cnsInputSourceEntry": cnsInputSourceEntry,
       "cnsInpSrcNetsyncIndex": cnsInpSrcNetsyncIndex,
       "cnsInpSrcName": cnsInpSrcName,
       "cnsInpSrcIntfType": cnsInpSrcIntfType,
       "cnsInpSrcPriority": cnsInpSrcPriority,
       "cnsInpSrcESMCCap": cnsInpSrcESMCCap,
       "cnsInpSrcSSMCap": cnsInpSrcSSMCap,
       "cnsInpSrcQualityLevelTxCfg": cnsInpSrcQualityLevelTxCfg,
       "cnsInpSrcQualityLevelRxCfg": cnsInpSrcQualityLevelRxCfg,
       "cnsInpSrcQualityLevelTx": cnsInpSrcQualityLevelTx,
       "cnsInpSrcQualityLevelRx": cnsInpSrcQualityLevelRx,
       "cnsInpSrcQualityLevel": cnsInpSrcQualityLevel,
       "cnsInpSrcHoldoffTime": cnsInpSrcHoldoffTime,
       "cnsInpSrcWtrTime": cnsInpSrcWtrTime,
       "cnsInpSrcLockout": cnsInpSrcLockout,
       "cnsInpSrcSignalFailure": cnsInpSrcSignalFailure,
       "cnsInpSrcAlarm": cnsInpSrcAlarm,
       "cnsInpSrcAlarmInfo": cnsInpSrcAlarmInfo,
       "cnsInpSrcFSW": cnsInpSrcFSW,
       "cnsInpSrcMSW": cnsInpSrcMSW,
       "cnsExtOutputTable": cnsExtOutputTable,
       "cnsExtOutputEntry": cnsExtOutputEntry,
       "cnsExtOutListIndex": cnsExtOutListIndex,
       "cnsExtOutSelNetsyncIndex": cnsExtOutSelNetsyncIndex,
       "cnsExtOutName": cnsExtOutName,
       "cnsExtOutIntfType": cnsExtOutIntfType,
       "cnsExtOutQualityLevel": cnsExtOutQualityLevel,
       "cnsExtOutPriority": cnsExtOutPriority,
       "cnsExtOutFSW": cnsExtOutFSW,
       "cnsExtOutMSW": cnsExtOutMSW,
       "cnsExtOutSquelch": cnsExtOutSquelch,
       "cnsT4ClockSourceTable": cnsT4ClockSourceTable,
       "cnsT4ClockSourceEntry": cnsT4ClockSourceEntry,
       "cnsT4ClkSrcNetsyncIndex": cnsT4ClkSrcNetsyncIndex,
       "cnsT4ClkSrcName": cnsT4ClkSrcName,
       "cnsT4ClkSrcIntfType": cnsT4ClkSrcIntfType,
       "cnsT4ClkSrcPriority": cnsT4ClkSrcPriority,
       "cnsT4ClkSrcESMCCap": cnsT4ClkSrcESMCCap,
       "cnsT4ClkSrcSSMCap": cnsT4ClkSrcSSMCap,
       "cnsT4ClkSrcQualityLevelTxCfg": cnsT4ClkSrcQualityLevelTxCfg,
       "cnsT4ClkSrcQualityLevelRxCfg": cnsT4ClkSrcQualityLevelRxCfg,
       "cnsT4ClkSrcQualityLevelTx": cnsT4ClkSrcQualityLevelTx,
       "cnsT4ClkSrcQualityLevelRx": cnsT4ClkSrcQualityLevelRx,
       "cnsT4ClkSrcQualityLevel": cnsT4ClkSrcQualityLevel,
       "cnsT4ClkSrcHoldoffTime": cnsT4ClkSrcHoldoffTime,
       "cnsT4ClkSrcWtrTime": cnsT4ClkSrcWtrTime,
       "cnsT4ClkSrcLockout": cnsT4ClkSrcLockout,
       "cnsT4ClkSrcSignalFailure": cnsT4ClkSrcSignalFailure,
       "cnsT4ClkSrcAlarm": cnsT4ClkSrcAlarm,
       "cnsT4ClkSrcAlarmInfo": cnsT4ClkSrcAlarmInfo,
       "cnsT4ClkSrcFSW": cnsT4ClkSrcFSW,
       "cnsT4ClkSrcMSW": cnsT4ClkSrcMSW,
       "cnsNotifObjects": cnsNotifObjects,
       "cnsInpSrcFailClear": cnsInpSrcFailClear,
       "cnsInpSrcAlarmClear": cnsInpSrcAlarmClear,
       "ciscoNetsyncMIBNotifControl": ciscoNetsyncMIBNotifControl,
       "cnsMIBEnableStatusNotification": cnsMIBEnableStatusNotification,
       "ciscoNetsyncMIBConform": ciscoNetsyncMIBConform,
       "ciscoNetsyncMIBCompliances": ciscoNetsyncMIBCompliances,
       "ciscoNetsyncMIBCompliance": ciscoNetsyncMIBCompliance,
       "ciscoNetsyncMIBGroups": ciscoNetsyncMIBGroups,
       "cnsClkSelGlobalObjectGroup": cnsClkSelGlobalObjectGroup,
       "cnsSelectedInputSourceObjectGroup": cnsSelectedInputSourceObjectGroup,
       "cnsInputSourceObjectGroup": cnsInputSourceObjectGroup,
       "cnsExtOutputObjectGroup": cnsExtOutputObjectGroup,
       "cnsT4ClkSrcObjectGroup": cnsT4ClkSrcObjectGroup,
       "cnsMIBNotifEnablesGroup": cnsMIBNotifEnablesGroup,
       "ciscoNetsyncMIBNotificationGroup": ciscoNetsyncMIBNotificationGroup}
)
