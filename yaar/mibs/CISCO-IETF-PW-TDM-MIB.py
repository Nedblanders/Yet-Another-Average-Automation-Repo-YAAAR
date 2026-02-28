# SNMP MIB module (CISCO-IETF-PW-TDM-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IETF-PW-TDM-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:34:09 2026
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

(cpwVcIndex,) = mibBuilder.importSymbols(
    "CISCO-IETF-PW-MIB",
    "cpwVcIndex")

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(InterfaceIndexOrZero,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero")

(PerfCurrentCount,
 PerfIntervalCount) = mibBuilder.importSymbols(
    "PerfHist-TC-MIB",
    "PerfCurrentCount",
    "PerfIntervalCount")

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
 RowStatus,
 StorageType,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

cpwCTDMMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 131)
)
if mibBuilder.loadTexts:
    cpwCTDMMIB.setRevisions(
        ("2006-07-21 00:00",
         "2006-03-01 00:00",
         "2005-10-23 00:00",
         "2005-07-12 00:00",
         "2004-04-20 00:00")
    )
if mibBuilder.loadTexts:
    cpwCTDMMIB.setLastUpdated("200607210000Z")
if mibBuilder.loadTexts:
    cpwCTDMMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    cpwCTDMMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 SA Tel: +1 800 553-NETS Email: cs-atm@cisco.com")
if mibBuilder.loadTexts:
    cpwCTDMMIB.setDescription("This MIB contains managed object definitions for encapsulating TDM (T1,E1, T3, E3, NxDS0) as pseudo-wires over packet-switching networks (PSN). This MIB supplements the CISCO-IETF-PW-MIB. The CISCO-IETF-PW-MIB contains structures and MIB associations generic to Pseudo-Wire (PW) emulation. PW-specific MIBs (such as this) contain config and stats for specific PW types.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CpwTDMCfgIndex(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "Index into any of the relevant pwCXXXCfgTable."


# MIB Managed Objects in the order of their OIDs

_CpwCTDMNotifications_ObjectIdentity = ObjectIdentity
cpwCTDMNotifications = _CpwCTDMNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 0)
)
_CpwCTDMObjects_ObjectIdentity = ObjectIdentity
cpwCTDMObjects = _CpwCTDMObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1)
)
_CpwCTDMTable_Object = MibTable
cpwCTDMTable = _CpwCTDMTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 1)
)
if mibBuilder.loadTexts:
    cpwCTDMTable.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMTable.setDescription("This table contains basic information including ifIndex, and pointers to entries in the relevant TDM config tables for this TDM PW.")
_CpwCTDMEntry_Object = MibTableRow
cpwCTDMEntry = _CpwCTDMEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 1, 1)
)
cpwCTDMEntry.setIndexNames(
    (0, "CISCO-IETF-PW-MIB", "cpwVcIndex"),
)
if mibBuilder.loadTexts:
    cpwCTDMEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMEntry.setDescription("This table is indexed by the same index that was created for the associated entry in the VC Table (in the CISCO-IETF-PW-MIB). - The CpwVcIndex. An entry is created in this table by the agent for every entry in the cpwVcTable with a cpwVcType equal to one of the following: e1Satop(12), t1Satop(13), e3Satop(14), t3Satop(15), basicCesPsn(16), basicTdmIp(17), tdmCasCesPsn(18), tdmCasTdmIp(19).")


class _CpwCTDMRate_Type(Integer32):
    """Custom type cpwCTDMRate based on Integer32"""
    defaultValue = 32


_CpwCTDMRate_Type.__name__ = "Integer32"
_CpwCTDMRate_Object = MibTableColumn
cpwCTDMRate = _CpwCTDMRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 1, 1, 1),
    _CpwCTDMRate_Type()
)
cpwCTDMRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpwCTDMRate.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMRate.setReference("Control Protocol Extensions for Setup of TDM Pseudowires [TDMCP-EXT], describes extension to the PWE3 control protocol and PWE3 IANA allocations required for setup of TDM pseudo wires.")
if mibBuilder.loadTexts:
    cpwCTDMRate.setDescription("The parameter represents the bit-rate of the TDM service in multiples of the 'basic' 64 Kbit/s rate. It complements the definition of cpwVcType used in CISCO-IETF-PW-MIB. For structure-agnostic the following should be used: a) Satop E1 - 32 b) Satop T1 emulation: i) MUST be set to 24 in the basic emulation mode ii) MUST be set to 25 for the 'Octet-aligned T1' emulation mode c) Satop E3 - 535 d) Satop T3 - 699 For all kinds of structure-aware emulation, this parameter MUST be set to N where N is the number of DS0 channels in the corresponding attachment circuit.")
_CpwCTDMIfIndex_Type = InterfaceIndexOrZero
_CpwCTDMIfIndex_Object = MibTableColumn
cpwCTDMIfIndex = _CpwCTDMIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 1, 1, 2),
    _CpwCTDMIfIndex_Type()
)
cpwCTDMIfIndex.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpwCTDMIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMIfIndex.setDescription("This is a unique index within the ifTable. It represents the interface index of the full link or the interface index for the bundle holding the group of time slots to be transmitted via this PW connection. A value of zero indicates an interface index that has yet to be determined. Once set, if the TDM ifIndex is (for some reason) later removed, the agent SHOULD delete the associated PW rows (e.g., this cpwCTDMTable entry). If the agent does not delete the rows, the agent MUST set this object to zero.")
_CpwCGenTDMCfgIndex_Type = CpwTDMCfgIndex
_CpwCGenTDMCfgIndex_Object = MibTableColumn
cpwCGenTDMCfgIndex = _CpwCGenTDMCfgIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 1, 1, 3),
    _CpwCGenTDMCfgIndex_Type()
)
cpwCGenTDMCfgIndex.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpwCGenTDMCfgIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpwCGenTDMCfgIndex.setDescription("Index to the generic parameters in the TDM configuration table that appears in this MIB module. It is likely that multiple TDM PWs of the same characteristic will share a single TDM Cfg entry.")
_CpwCRelTDMCfgIndex_Type = CpwTDMCfgIndex
_CpwCRelTDMCfgIndex_Object = MibTableColumn
cpwCRelTDMCfgIndex = _CpwCRelTDMCfgIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 1, 1, 4),
    _CpwCRelTDMCfgIndex_Type()
)
cpwCRelTDMCfgIndex.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpwCRelTDMCfgIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpwCRelTDMCfgIndex.setDescription("Index to the relevant TDM configuration table entry that appears in one of the related MIB modules such as TDMoIP or CESoPSN. It is likely that multiple TDM PWs of the same characteristic will share a single configuration entry of the relevant type. The value 0 implies no entry in other related MIB")


class _CpwCTDMConfigError_Type(Bits):
    """Custom type cpwCTDMConfigError based on Bits"""
    namedValues = NamedValues(
        *(("other", 0),
          ("tdmTypeIncompatible", 1),
          ("peerRtpIncompatible", 2),
          ("peerPayloadSizeIncompatible", 3))
    )

_CpwCTDMConfigError_Type.__name__ = "Bits"
_CpwCTDMConfigError_Object = MibTableColumn
cpwCTDMConfigError = _CpwCTDMConfigError_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 1, 1, 5),
    _CpwCTDMConfigError_Type()
)
cpwCTDMConfigError.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMConfigError.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMConfigError.setDescription("Any of the bits are set if the local configuration is not compatible with the peer configuration as available from the various parameters options. -tdmTypeIncompatible bit is set if the local configuration is not carrying the same TDM type as the peer configuration. -peerRtpIncompatible bit is set if the local configuration is configured to send RTP packets for this PW, and the remote is not capable of accepting RTP packets. -peerPayloadSizeIncompatible bit is set if the local configuration is not carrying the same Payload Size as the peer configuration.")


class _CpwCTDMTimeElapsed_Type(Integer32):
    """Custom type cpwCTDMTimeElapsed based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 900),
    )


_CpwCTDMTimeElapsed_Type.__name__ = "Integer32"
_CpwCTDMTimeElapsed_Object = MibTableColumn
cpwCTDMTimeElapsed = _CpwCTDMTimeElapsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 1, 1, 6),
    _CpwCTDMTimeElapsed_Type()
)
cpwCTDMTimeElapsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMTimeElapsed.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMTimeElapsed.setUnits("seconds")
if mibBuilder.loadTexts:
    cpwCTDMTimeElapsed.setDescription("The number of seconds, including partial seconds, that have elapsed since the beginning of the current measurement period. If, for some reason, such as an adjustment in the system's time-of-day clock, the current interval exceeds the maximum value, the agent will return the maximum value.")


class _CpwCTDMValidIntervals_Type(Integer32):
    """Custom type cpwCTDMValidIntervals based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_CpwCTDMValidIntervals_Type.__name__ = "Integer32"
_CpwCTDMValidIntervals_Object = MibTableColumn
cpwCTDMValidIntervals = _CpwCTDMValidIntervals_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 1, 1, 7),
    _CpwCTDMValidIntervals_Type()
)
cpwCTDMValidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMValidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMValidIntervals.setUnits("minutes")
if mibBuilder.loadTexts:
    cpwCTDMValidIntervals.setDescription("The number of previous 15-minute intervals for which data was collected. An agent with TDM capability must be capable of supporting at least n intervals. The minimum value of n is 4, The default of n is 32 and the maximum value of n is 96. The value will be <n> unless the measurement was (re-) started within the last (<n>*15) minutes, in which case the value will be the number of complete 15 minute intervals for which the agent has at least some data. In certain cases(e.g., in the case where the agent is a proxy) it is possible that some intervals are unavailable. In this case, this interval is the maximum interval number for which data is available.")


class _CpwCTDMValidDayIntervals_Type(Integer32):
    """Custom type cpwCTDMValidDayIntervals based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 30),
    )


_CpwCTDMValidDayIntervals_Type.__name__ = "Integer32"
_CpwCTDMValidDayIntervals_Object = MibTableColumn
cpwCTDMValidDayIntervals = _CpwCTDMValidDayIntervals_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 1, 1, 8),
    _CpwCTDMValidDayIntervals_Type()
)
cpwCTDMValidDayIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMValidDayIntervals.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMValidDayIntervals.setUnits("days")
if mibBuilder.loadTexts:
    cpwCTDMValidDayIntervals.setDescription("The number of previous days for which data was collected. An agent with TDM capability must be capable of supporting at least n intervals. The minimum value of n is 1, The default of n is 1 and the maximum value of n is 30.")


class _CpwCTDMCurrentIndications_Type(Bits):
    """Custom type cpwCTDMCurrentIndications based on Bits"""
    namedValues = NamedValues(
        *(("other", 0),
          ("strayPacket", 1),
          ("malformedPacket", 2),
          ("excessivePktLossRate", 3),
          ("bufferOverrun", 4),
          ("bufferUnderrun", 5),
          ("remotePktLoss", 6),
          ("pktMisOrder", 7),
          ("packetLoss", 8),
          ("tdmFault", 9))
    )

_CpwCTDMCurrentIndications_Type.__name__ = "Bits"
_CpwCTDMCurrentIndications_Object = MibTableColumn
cpwCTDMCurrentIndications = _CpwCTDMCurrentIndications_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 1, 1, 9),
    _CpwCTDMCurrentIndications_Type()
)
cpwCTDMCurrentIndications.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMCurrentIndications.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMCurrentIndications.setDescription("The following defects should be detected and reported upon request: -Stray packets MAY be detected by the PSN and multiplexing layers. Stray packets MUST be discarded by the CE-bound IWF and their detection MUST NOT affect mechanisms for detection of packet loss. -Malformed packets are detected by mismatch between the expected packet size (taking the value of the L bit into account) and the actual packet size inferred from the PSN and multiplexing layers. Malformed in-order packets MUST be discarded by the CE-bound IWF and replacement data generated as for lost packets. -Excessive packet loss rate is detected by computing the average packet loss rate over the value of cpwCTDMAvePktLossTimeWindow and comparing it with a preconfigured threshold [SATOP]. -Buffer overrun is detected in the normal operation state when the CE bound IWF's jitter buffer cannot accommodate newly arrived packets. -Remote packet loss is indicated by reception of packets with their R bit set. -Packet misorder is detected by looking at the Sequence number provided by the control word. -TDM Fault, if L bit in the control word is set, it indicates that TDM data carried in the payload is invalid due an attachment circuit fault. When the L bit is set the payload MAY be omitted in order to conserve bandwidth. Note: the algorithm used to capture these indications is implementation specific.")


class _CpwCTDMLatchedIndications_Type(Bits):
    """Custom type cpwCTDMLatchedIndications based on Bits"""
    namedValues = NamedValues(
        *(("other", 0),
          ("staryPacket", 1),
          ("malformedPacket", 2),
          ("excessivePktLossRate", 3),
          ("bufferOverrun", 4),
          ("bufferUnderrun", 5),
          ("remotePktLoss", 6),
          ("pktMisOrder", 7),
          ("packetLoss", 8),
          ("tdmFault", 9))
    )

_CpwCTDMLatchedIndications_Type.__name__ = "Bits"
_CpwCTDMLatchedIndications_Object = MibTableColumn
cpwCTDMLatchedIndications = _CpwCTDMLatchedIndications_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 1, 1, 10),
    _CpwCTDMLatchedIndications_Type()
)
cpwCTDMLatchedIndications.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMLatchedIndications.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMLatchedIndications.setDescription("The state of TDM indicators when the TDM PW last declared an error second (either as ES, SES or a second with errors inside a UAS) condition. At this time, only LOPS can create a failure. Since indicators other than LOPS are useful, all are latched here. For bit definitions, see cpwCTDMCurrentIndications above. Note: the algorithm used to latch these indications when entering a defect state is implementation specific.")
_CpwCTDMLastEsTimeStamp_Type = TimeStamp
_CpwCTDMLastEsTimeStamp_Object = MibTableColumn
cpwCTDMLastEsTimeStamp = _CpwCTDMLastEsTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 1, 1, 11),
    _CpwCTDMLastEsTimeStamp_Type()
)
cpwCTDMLastEsTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMLastEsTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMLastEsTimeStamp.setDescription("The value of sysUpTime at the most recent occasion at which the TDM PW entered the ES or SES state.")
_CpwCTDMCfgIndexNext_Type = Unsigned32
_CpwCTDMCfgIndexNext_Object = MibScalar
cpwCTDMCfgIndexNext = _CpwCTDMCfgIndexNext_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 2),
    _CpwCTDMCfgIndexNext_Type()
)
cpwCTDMCfgIndexNext.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMCfgIndexNext.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMCfgIndexNext.setDescription("This object contains the value to be used for cpwCTDMCfgIndex when creating entries in the cpwCTDMCfgTable. The value 0 indicates that no unassigned entries are available. To obtain the value of cpwCTDMCfgIndexNext for a new entry in the cpwCTDMCfgTable, the manager issues a management protocol retrieval operation. The agent will determine through its local policy when this index value will be made available for reuse.")
_CpwCTDMCfgTable_Object = MibTable
cpwCTDMCfgTable = _CpwCTDMCfgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 3)
)
if mibBuilder.loadTexts:
    cpwCTDMCfgTable.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMCfgTable.setDescription("This table contains a set of parameters that may be referenced by one or more TDM PWs in cpwCTDMTable.")
_CpwCTDMCfgEntry_Object = MibTableRow
cpwCTDMCfgEntry = _CpwCTDMCfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 3, 1)
)
cpwCTDMCfgEntry.setIndexNames(
    (0, "CISCO-IETF-PW-TDM-MIB", "cpwCTDMCfgIndex"),
)
if mibBuilder.loadTexts:
    cpwCTDMCfgEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMCfgEntry.setDescription("These parameters define the characteristics of a TDM PW. They are grouped here to ease NMS burden. Once an entry is created here it may be re-used by many PWs.")
_CpwCTDMCfgIndex_Type = CpwTDMCfgIndex
_CpwCTDMCfgIndex_Object = MibTableColumn
cpwCTDMCfgIndex = _CpwCTDMCfgIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 3, 1, 1),
    _CpwCTDMCfgIndex_Type()
)
cpwCTDMCfgIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpwCTDMCfgIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMCfgIndex.setDescription("Index to an entry in this table. The value is a copy of the assigned cpwCTDMCfgIndexNext.")


class _CpwCTDMCfgConfErr_Type(Bits):
    """Custom type cpwCTDMCfgConfErr based on Bits"""
    namedValues = NamedValues(
        *(("other", 0),
          ("payloadSize", 1),
          ("jtrBfrDepth", 2))
    )

_CpwCTDMCfgConfErr_Type.__name__ = "Bits"
_CpwCTDMCfgConfErr_Object = MibTableColumn
cpwCTDMCfgConfErr = _CpwCTDMCfgConfErr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 3, 1, 2),
    _CpwCTDMCfgConfErr_Type()
)
cpwCTDMCfgConfErr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMCfgConfErr.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMCfgConfErr.setDescription("This object indicates the various configuration errors, illegal settings within the cpwCTDMCfg table. The errors can be due to several reasons, like Payload size mismatch or Jitter Buffer depth value mistmatch. payloadSize - This bit is set if there is Payload size mismatch between the local and peer configurations. jtrBfrDepth - This bit is set if there is Jitter Buffer depth value mistmatch. other - This bit is set if the error is not due to payloadSize and jtrBfrDepth mismatch.")


class _CpwCTDMCfgPayloadSize_Type(Unsigned32):
    """Custom type cpwCTDMCfgPayloadSize based on Unsigned32"""
    defaultValue = 32


_CpwCTDMCfgPayloadSize_Type.__name__ = "Unsigned32"
_CpwCTDMCfgPayloadSize_Object = MibTableColumn
cpwCTDMCfgPayloadSize = _CpwCTDMCfgPayloadSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 3, 1, 3),
    _CpwCTDMCfgPayloadSize_Type()
)
cpwCTDMCfgPayloadSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwCTDMCfgPayloadSize.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMCfgPayloadSize.setUnits("bytes")
if mibBuilder.loadTexts:
    cpwCTDMCfgPayloadSize.setDescription("The value of this object indicates the PayLoad Size (in bytes) to be defined during the PW setUp. Upon TX, implementation must be capable of carrying that amount of bytes. Upon RX, when the LEN field is set to 0, the payload of packet MUST assume this size, and if the actual packet size is inconsistent with this length, the packet MUST be considered to be malformed.")


class _CpwCTDMCfgPktReorder_Type(TruthValue):
    """Custom type cpwCTDMCfgPktReorder based on TruthValue"""
    defaultValue = 1


_CpwCTDMCfgPktReorder_Type.__name__ = "TruthValue"
_CpwCTDMCfgPktReorder_Object = MibTableColumn
cpwCTDMCfgPktReorder = _CpwCTDMCfgPktReorder_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 3, 1, 4),
    _CpwCTDMCfgPktReorder_Type()
)
cpwCTDMCfgPktReorder.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwCTDMCfgPktReorder.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMCfgPktReorder.setDescription("If set to true, CE bound packets are queued in the jitter buffer, out of order packets are re-ordered. The maximum sequence number differential (i.e., the range in which re-sequencing can occur) is dependant on the depth of the jitter buffer. See cpwCTDMCfgJtrBfrDepth.")


class _CpwCTDMCfgRtpHdrUsed_Type(TruthValue):
    """Custom type cpwCTDMCfgRtpHdrUsed based on TruthValue"""
    defaultValue = 2


_CpwCTDMCfgRtpHdrUsed_Type.__name__ = "TruthValue"
_CpwCTDMCfgRtpHdrUsed_Object = MibTableColumn
cpwCTDMCfgRtpHdrUsed = _CpwCTDMCfgRtpHdrUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 3, 1, 5),
    _CpwCTDMCfgRtpHdrUsed_Type()
)
cpwCTDMCfgRtpHdrUsed.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwCTDMCfgRtpHdrUsed.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMCfgRtpHdrUsed.setReference("RFC 4553, which describes a pseudowire encapsulation for TDM (T1, E1, T3, E3) bit-streams disregards any structure that may be imposed on these streams.")
if mibBuilder.loadTexts:
    cpwCTDMCfgRtpHdrUsed.setDescription("If the value of this object is set to false, then a RTP header is not pre-pended to the TDM packet.")


class _CpwCTDMCfgJtrBfrDepth_Type(Unsigned32):
    """Custom type cpwCTDMCfgJtrBfrDepth based on Unsigned32"""
    defaultValue = 3000


_CpwCTDMCfgJtrBfrDepth_Type.__name__ = "Unsigned32"
_CpwCTDMCfgJtrBfrDepth_Object = MibTableColumn
cpwCTDMCfgJtrBfrDepth = _CpwCTDMCfgJtrBfrDepth_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 3, 1, 6),
    _CpwCTDMCfgJtrBfrDepth_Type()
)
cpwCTDMCfgJtrBfrDepth.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwCTDMCfgJtrBfrDepth.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMCfgJtrBfrDepth.setUnits("microsecond")
if mibBuilder.loadTexts:
    cpwCTDMCfgJtrBfrDepth.setDescription("The size of this buffer SHOULD be locally configured to allow accommodation to the PSN-specific packet delay variation. If configured to a value not supported by the implementation, the agent MUST return an error code 'jtrBfrDepth' in 'cpwCTDMConfigError '. Jitter buffers are a limited resource to be managed. The actual size should be at least twice as big as the value of cpwCTDMCfgJtrBfrDepth")


class _CpwCTDMCfgPayloadSuppression_Type(Integer32):
    """Custom type cpwCTDMCfgPayloadSuppression based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enable", 1),
          ("disable", 2))
    )


_CpwCTDMCfgPayloadSuppression_Type.__name__ = "Integer32"
_CpwCTDMCfgPayloadSuppression_Object = MibTableColumn
cpwCTDMCfgPayloadSuppression = _CpwCTDMCfgPayloadSuppression_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 3, 1, 7),
    _CpwCTDMCfgPayloadSuppression_Type()
)
cpwCTDMCfgPayloadSuppression.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwCTDMCfgPayloadSuppression.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMCfgPayloadSuppression.setDescription("This object indicates whether the Payload suppression is eanbled or disabled. Payload MAY be omitted in order to conserve bandwidth. enable - Payload suppression is allowed. disable - No Payload suppresion under any condition.")


class _CpwCTDMCfgConsecPktsInSynch_Type(Unsigned32):
    """Custom type cpwCTDMCfgConsecPktsInSynch based on Unsigned32"""
    defaultValue = 2


_CpwCTDMCfgConsecPktsInSynch_Type.__name__ = "Unsigned32"
_CpwCTDMCfgConsecPktsInSynch_Object = MibTableColumn
cpwCTDMCfgConsecPktsInSynch = _CpwCTDMCfgConsecPktsInSynch_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 3, 1, 8),
    _CpwCTDMCfgConsecPktsInSynch_Type()
)
cpwCTDMCfgConsecPktsInSynch.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwCTDMCfgConsecPktsInSynch.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMCfgConsecPktsInSynch.setUnits("packets")
if mibBuilder.loadTexts:
    cpwCTDMCfgConsecPktsInSynch.setReference("RFC 4553, which describes a pseudowire encapsulation for TDM (T1, E1, T3, E3) bit-streams that disregards any structure that may be imposed on these streams.")
if mibBuilder.loadTexts:
    cpwCTDMCfgConsecPktsInSynch.setDescription("The number of consecutive packets with sequential sequence numbers that are required to exit the Loss of Packets (LOPS) state.")


class _CpwCTDMCfgConsecMissPktsOutSynch_Type(Unsigned32):
    """Custom type cpwCTDMCfgConsecMissPktsOutSynch based on Unsigned32"""
    defaultValue = 10


_CpwCTDMCfgConsecMissPktsOutSynch_Type.__name__ = "Unsigned32"
_CpwCTDMCfgConsecMissPktsOutSynch_Object = MibTableColumn
cpwCTDMCfgConsecMissPktsOutSynch = _CpwCTDMCfgConsecMissPktsOutSynch_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 3, 1, 9),
    _CpwCTDMCfgConsecMissPktsOutSynch_Type()
)
cpwCTDMCfgConsecMissPktsOutSynch.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwCTDMCfgConsecMissPktsOutSynch.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMCfgConsecMissPktsOutSynch.setUnits("packets")
if mibBuilder.loadTexts:
    cpwCTDMCfgConsecMissPktsOutSynch.setReference("RFC 4553, which describes a pseudowire encapsulation for TDM (T1, E1, T3, E3) bit-streams that disregards any structure that may be imposed on these streams.")
if mibBuilder.loadTexts:
    cpwCTDMCfgConsecMissPktsOutSynch.setDescription("The number of consecutive missing packets that are required to enter the LOPS state.")


class _CpwCTDMCfgSetUp2SynchTimeOut_Type(Unsigned32):
    """Custom type cpwCTDMCfgSetUp2SynchTimeOut based on Unsigned32"""
    defaultValue = 5000


_CpwCTDMCfgSetUp2SynchTimeOut_Type.__name__ = "Unsigned32"
_CpwCTDMCfgSetUp2SynchTimeOut_Object = MibTableColumn
cpwCTDMCfgSetUp2SynchTimeOut = _CpwCTDMCfgSetUp2SynchTimeOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 3, 1, 10),
    _CpwCTDMCfgSetUp2SynchTimeOut_Type()
)
cpwCTDMCfgSetUp2SynchTimeOut.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwCTDMCfgSetUp2SynchTimeOut.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMCfgSetUp2SynchTimeOut.setUnits("millisecond")
if mibBuilder.loadTexts:
    cpwCTDMCfgSetUp2SynchTimeOut.setDescription("The amount of time the host should wait before declaring the pseudo wire in down state, if the number of consecutive TDM packets that have been received after changing the administrative status to up and after finalization of signaling (if supported) between the two PEs is smaller than cpwCTDMCfgConsecPktsInSynch. Once the the PW has OperStatus of 'up' this parameter is no longer valid. This parameter is defined to ensure that the host does not prematurely inform failure of the PW. In particular PW 'down' notifications should not be sent before expiration of this timer. This parameter is valid only after adminisrative changes of the status of the PW. If the PW fails due to network impairments a 'down' notification should be sent.")


class _CpwCTDMCfgPktReplacePolicy_Type(Integer32):
    """Custom type cpwCTDMCfgPktReplacePolicy based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("ais", 1),
          ("implementationSpecific", 2))
    )


_CpwCTDMCfgPktReplacePolicy_Type.__name__ = "Integer32"
_CpwCTDMCfgPktReplacePolicy_Object = MibTableColumn
cpwCTDMCfgPktReplacePolicy = _CpwCTDMCfgPktReplacePolicy_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 3, 1, 11),
    _CpwCTDMCfgPktReplacePolicy_Type()
)
cpwCTDMCfgPktReplacePolicy.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwCTDMCfgPktReplacePolicy.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMCfgPktReplacePolicy.setDescription("This parameter determines the value to be played when CE bound packets have over/underflow the jitter buffer, or are missing for any reason. This AIS (Alarm Indication Signal) pattern is sent (played) on the TDM line. ais - AIS (Alarm Indication Signal) pattern is sent (played) on the TDM line. implementationSpecific - Implementation specific pattern is sent on the TDM line.")


class _CpwCTDMCfgAvePktLossTimeWindow_Type(Integer32):
    """Custom type cpwCTDMCfgAvePktLossTimeWindow based on Integer32"""
    defaultValue = 20


_CpwCTDMCfgAvePktLossTimeWindow_Type.__name__ = "Integer32"
_CpwCTDMCfgAvePktLossTimeWindow_Object = MibTableColumn
cpwCTDMCfgAvePktLossTimeWindow = _CpwCTDMCfgAvePktLossTimeWindow_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 3, 1, 12),
    _CpwCTDMCfgAvePktLossTimeWindow_Type()
)
cpwCTDMCfgAvePktLossTimeWindow.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwCTDMCfgAvePktLossTimeWindow.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMCfgAvePktLossTimeWindow.setUnits("millisecond")
if mibBuilder.loadTexts:
    cpwCTDMCfgAvePktLossTimeWindow.setDescription("The length of time over which the average packet loss rate should be computed to detect Excessive packet loss rate")


class _CpwCTDMCfgExcessivePktLossThreshold_Type(Unsigned32):
    """Custom type cpwCTDMCfgExcessivePktLossThreshold based on Unsigned32"""
    defaultValue = 2


_CpwCTDMCfgExcessivePktLossThreshold_Type.__name__ = "Unsigned32"
_CpwCTDMCfgExcessivePktLossThreshold_Object = MibTableColumn
cpwCTDMCfgExcessivePktLossThreshold = _CpwCTDMCfgExcessivePktLossThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 3, 1, 13),
    _CpwCTDMCfgExcessivePktLossThreshold_Type()
)
cpwCTDMCfgExcessivePktLossThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwCTDMCfgExcessivePktLossThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMCfgExcessivePktLossThreshold.setDescription("Excessive packet loss rate is detected by computing the average packetloss rate over a cpwCTDMCfgAvePktLossTimeWindow amount of time and comparing it with this threshold value.")


class _CpwCTDMCfgAlarmThreshold_Type(Unsigned32):
    """Custom type cpwCTDMCfgAlarmThreshold based on Unsigned32"""
    defaultValue = 2500


_CpwCTDMCfgAlarmThreshold_Type.__name__ = "Unsigned32"
_CpwCTDMCfgAlarmThreshold_Object = MibTableColumn
cpwCTDMCfgAlarmThreshold = _CpwCTDMCfgAlarmThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 3, 1, 14),
    _CpwCTDMCfgAlarmThreshold_Type()
)
cpwCTDMCfgAlarmThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwCTDMCfgAlarmThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMCfgAlarmThreshold.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cpwCTDMCfgAlarmThreshold.setDescription("Alarms are only reported when the defect state persists for the length of time specified by this object. The object's unit is millisec")


class _CpwCTDMCfgClearAlarmThreshold_Type(Unsigned32):
    """Custom type cpwCTDMCfgClearAlarmThreshold based on Unsigned32"""
    defaultValue = 10000


_CpwCTDMCfgClearAlarmThreshold_Type.__name__ = "Unsigned32"
_CpwCTDMCfgClearAlarmThreshold_Object = MibTableColumn
cpwCTDMCfgClearAlarmThreshold = _CpwCTDMCfgClearAlarmThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 3, 1, 15),
    _CpwCTDMCfgClearAlarmThreshold_Type()
)
cpwCTDMCfgClearAlarmThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwCTDMCfgClearAlarmThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMCfgClearAlarmThreshold.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cpwCTDMCfgClearAlarmThreshold.setDescription("Alarm MUST be cleared after the corresponding defect is undetected for the amount of time specified by this object. The object's unit is millisec")


class _CpwCTDMCfgMissingPktsToSes_Type(Unsigned32):
    """Custom type cpwCTDMCfgMissingPktsToSes based on Unsigned32"""
    defaultValue = 3


_CpwCTDMCfgMissingPktsToSes_Type.__name__ = "Unsigned32"
_CpwCTDMCfgMissingPktsToSes_Object = MibTableColumn
cpwCTDMCfgMissingPktsToSes = _CpwCTDMCfgMissingPktsToSes_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 3, 1, 16),
    _CpwCTDMCfgMissingPktsToSes_Type()
)
cpwCTDMCfgMissingPktsToSes.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwCTDMCfgMissingPktsToSes.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMCfgMissingPktsToSes.setUnits("seconds")
if mibBuilder.loadTexts:
    cpwCTDMCfgMissingPktsToSes.setDescription("Number of missing packets detected (consecutive or not) within a 1 second window to cause a Severely Error Second (SES) to be counted.")


class _CpwCTDMCfgTimestampMode_Type(Integer32):
    """Custom type cpwCTDMCfgTimestampMode based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("notApplicable", 1),
          ("absolute", 2),
          ("differential", 3))
    )


_CpwCTDMCfgTimestampMode_Type.__name__ = "Integer32"
_CpwCTDMCfgTimestampMode_Object = MibTableColumn
cpwCTDMCfgTimestampMode = _CpwCTDMCfgTimestampMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 3, 1, 17),
    _CpwCTDMCfgTimestampMode_Type()
)
cpwCTDMCfgTimestampMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwCTDMCfgTimestampMode.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMCfgTimestampMode.setDescription("Timestamp generation MAY be used in one of the following modes: 1. Absolute mode: the PSN-bound IWF sets timestamps using the clock recovered from the incoming TDM attachment circuit. As a consequence, the timestamps are closely correlated with the sequence numbers. All TDM implementations that support usage of the RTP header MUST support this mode. 2. Differential mode: Both IWFs have access to a common high-quality timing source, and this source is used for timestamp generation. Support of this mode is OPTIONAL.")


class _CpwCTDMCfgStorageType_Type(StorageType):
    """Custom type cpwCTDMCfgStorageType based on StorageType"""
    defaultValue = 3


_CpwCTDMCfgStorageType_Type.__name__ = "StorageType"
_CpwCTDMCfgStorageType_Object = MibTableColumn
cpwCTDMCfgStorageType = _CpwCTDMCfgStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 3, 1, 18),
    _CpwCTDMCfgStorageType_Type()
)
cpwCTDMCfgStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwCTDMCfgStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMCfgStorageType.setDescription("This variable indicates the storage type for this row. The following are the read-write objects in permanent(4) rows, that an agent must allow to be writable: cpwCTDMCfgPayloadSize, cpwCTDMCfgPktReorder, cpwCTDMCfgRtpHdrUsed, cpwCTDMCfgJtrBfrDepth, cpwCTDMCfgPayloadSuppression, cpwCTDMCfgConfErr.")
_CpwCTDMCfgRowStatus_Type = RowStatus
_CpwCTDMCfgRowStatus_Object = MibTableColumn
cpwCTDMCfgRowStatus = _CpwCTDMCfgRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 3, 1, 19),
    _CpwCTDMCfgRowStatus_Type()
)
cpwCTDMCfgRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwCTDMCfgRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMCfgRowStatus.setDescription("The status of this conceptual row. To create a row in this table, a manager must set this object to either createAndGo(4) or createAndWait(5). All of the columnar objects have to be set to valid values before the row can be activated. Default value will be automatically provisioned if for those objects not specified during row creation. No objects in cascading tables have to be populated with related data before the row can be activated. The following objects cannot be modified if the RowStatus is active: cpwCTDMCfgPayloadSize, cpwCTDMCfgRtpHdrUsed, cpwCTDMCfgJtrBfrDepth, and cpwCTDMCfgPayloadSuppression. If the RowStatus is active, the following parameters can be modified: cpwCTDMCfgConfErr, cpwCTDMCfgPktReorder, cpwCTDMCfgConsecPktsInSynch, cpwCTDMCfgConsecMissPktsOutSynch, cpwCTDMCfgSetUp2SynchTimeOut, cpwCTDMCfgPktReplacePolicy, cpwCTDMCfgAvePktLossTimeWindow, cpwCTDMCfgExcessivePktLossThreshold, cpwCTDMCfgAlarmThreshold, cpwCTDMCfgClearAlarmThreshold, cpwCTDMCfgMissingPktsToSes, cpwCTDMCfgTimestampMode, cpwCTDMCfgStorageType. A row may be deleted by setting the RowStatus to 'destroy'.")
_CpwCTDMPerfCurrentTable_Object = MibTable
cpwCTDMPerfCurrentTable = _CpwCTDMPerfCurrentTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 5)
)
if mibBuilder.loadTexts:
    cpwCTDMPerfCurrentTable.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerfCurrentTable.setDescription("This table provides TDM PW performance information. This includes current 15 minute interval counts. The table includes counters that work together to integrate errors and the lack of errors on the TDM PW. An error is caused by a missing packet. Missing packet can be a result of, packet loss in the network, (uncorrectable) packet out of sequence, packet length error, jitter buffer overflow, and jitter buffer underflow. The result is declaring whether or not the TDM PW is in Loss of Packet (LOPS) state.")
_CpwCTDMPerfCurrentEntry_Object = MibTableRow
cpwCTDMPerfCurrentEntry = _CpwCTDMPerfCurrentEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 5, 1)
)
cpwCTDMPerfCurrentEntry.setIndexNames(
    (0, "CISCO-IETF-PW-MIB", "cpwVcIndex"),
)
if mibBuilder.loadTexts:
    cpwCTDMPerfCurrentEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerfCurrentEntry.setDescription("An entry in this table is created by the agent for every cpwCTDMTable entry. After 15 minutes, the contents of this table entry are copied to a new entry in the cpwCTDMPerfInterval table and the counts in this entry are reset to zero.")
_CpwCTDMPerfCurrentMissingPkts_Type = PerfCurrentCount
_CpwCTDMPerfCurrentMissingPkts_Object = MibTableColumn
cpwCTDMPerfCurrentMissingPkts = _CpwCTDMPerfCurrentMissingPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 5, 1, 1),
    _CpwCTDMPerfCurrentMissingPkts_Type()
)
cpwCTDMPerfCurrentMissingPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMPerfCurrentMissingPkts.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerfCurrentMissingPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cpwCTDMPerfCurrentMissingPkts.setDescription("Number of missing packets (as detected via control word sequence number gaps).")
_CpwCTDMPerfCurrentPktsReOrder_Type = PerfCurrentCount
_CpwCTDMPerfCurrentPktsReOrder_Object = MibTableColumn
cpwCTDMPerfCurrentPktsReOrder = _CpwCTDMPerfCurrentPktsReOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 5, 1, 2),
    _CpwCTDMPerfCurrentPktsReOrder_Type()
)
cpwCTDMPerfCurrentPktsReOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMPerfCurrentPktsReOrder.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerfCurrentPktsReOrder.setUnits("packets")
if mibBuilder.loadTexts:
    cpwCTDMPerfCurrentPktsReOrder.setDescription("Number of packets detected out of sequence (via control word sequence number), but successfully re-ordered.")
_CpwCTDMPerfCurrentJtrBfrUnderruns_Type = PerfCurrentCount
_CpwCTDMPerfCurrentJtrBfrUnderruns_Object = MibTableColumn
cpwCTDMPerfCurrentJtrBfrUnderruns = _CpwCTDMPerfCurrentJtrBfrUnderruns_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 5, 1, 3),
    _CpwCTDMPerfCurrentJtrBfrUnderruns_Type()
)
cpwCTDMPerfCurrentJtrBfrUnderruns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMPerfCurrentJtrBfrUnderruns.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerfCurrentJtrBfrUnderruns.setDescription("Number of times a packet needed to be played out and the jitter buffer was empty.")
_CpwCTDMPerfCurrentMisOrderDropped_Type = PerfCurrentCount
_CpwCTDMPerfCurrentMisOrderDropped_Object = MibTableColumn
cpwCTDMPerfCurrentMisOrderDropped = _CpwCTDMPerfCurrentMisOrderDropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 5, 1, 4),
    _CpwCTDMPerfCurrentMisOrderDropped_Type()
)
cpwCTDMPerfCurrentMisOrderDropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMPerfCurrentMisOrderDropped.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerfCurrentMisOrderDropped.setUnits("packets")
if mibBuilder.loadTexts:
    cpwCTDMPerfCurrentMisOrderDropped.setDescription("Number of packets detected out of order(via control word sequence numbers), and could not be re-ordered, or could not fit in the jitter buffer.")
_CpwCTDMPerfCurrentMalformedPkt_Type = PerfCurrentCount
_CpwCTDMPerfCurrentMalformedPkt_Object = MibTableColumn
cpwCTDMPerfCurrentMalformedPkt = _CpwCTDMPerfCurrentMalformedPkt_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 5, 1, 5),
    _CpwCTDMPerfCurrentMalformedPkt_Type()
)
cpwCTDMPerfCurrentMalformedPkt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMPerfCurrentMalformedPkt.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerfCurrentMalformedPkt.setUnits("packets")
if mibBuilder.loadTexts:
    cpwCTDMPerfCurrentMalformedPkt.setDescription("Number of packets detected with unexpected size, or bad headers' stack")
_CpwCTDMPerfCurrentESs_Type = PerfCurrentCount
_CpwCTDMPerfCurrentESs_Object = MibTableColumn
cpwCTDMPerfCurrentESs = _CpwCTDMPerfCurrentESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 5, 1, 6),
    _CpwCTDMPerfCurrentESs_Type()
)
cpwCTDMPerfCurrentESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMPerfCurrentESs.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerfCurrentESs.setUnits("seconds")
if mibBuilder.loadTexts:
    cpwCTDMPerfCurrentESs.setDescription("The counter associated with the number of Error Seconds encountered. Any malformed packet, sequence error and similar are considered as error second")
_CpwCTDMPerfCurrentSESs_Type = PerfCurrentCount
_CpwCTDMPerfCurrentSESs_Object = MibTableColumn
cpwCTDMPerfCurrentSESs = _CpwCTDMPerfCurrentSESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 5, 1, 7),
    _CpwCTDMPerfCurrentSESs_Type()
)
cpwCTDMPerfCurrentSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMPerfCurrentSESs.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerfCurrentSESs.setUnits("seconds")
if mibBuilder.loadTexts:
    cpwCTDMPerfCurrentSESs.setDescription("The counter associated with the number of Severely Error Seconds encountered.")
_CpwCTDMPerfCurrentUASs_Type = PerfCurrentCount
_CpwCTDMPerfCurrentUASs_Object = MibTableColumn
cpwCTDMPerfCurrentUASs = _CpwCTDMPerfCurrentUASs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 5, 1, 8),
    _CpwCTDMPerfCurrentUASs_Type()
)
cpwCTDMPerfCurrentUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMPerfCurrentUASs.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerfCurrentUASs.setUnits("seconds")
if mibBuilder.loadTexts:
    cpwCTDMPerfCurrentUASs.setDescription("The counter associated with the number of Unavailable Seconds encountered. Any consequtive five seconds of SES are counted as one UAS")
_CpwCTDMPerfCurrentFC_Type = PerfCurrentCount
_CpwCTDMPerfCurrentFC_Object = MibTableColumn
cpwCTDMPerfCurrentFC = _CpwCTDMPerfCurrentFC_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 5, 1, 9),
    _CpwCTDMPerfCurrentFC_Type()
)
cpwCTDMPerfCurrentFC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMPerfCurrentFC.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerfCurrentFC.setDescription("This object represents the number of TDM failure events. A failure event begins when the LOPS failure is declared, and ends when the failure is cleared. A failure event that begins in one period and ends in another period is counted only in the period in which it begins.")
_CpwCTDMPerfIntervalTable_Object = MibTable
cpwCTDMPerfIntervalTable = _CpwCTDMPerfIntervalTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 6)
)
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalTable.setDescription("This table provides performance information per TDM PW similar to the cpwCTDMPerfCurrentTable above. However, these counts represent historical 15 minute intervals. Typically, this table will have a maximum of 96 entries for a 24 hour period, but is not limited to this.")
_CpwCTDMPerfIntervalEntry_Object = MibTableRow
cpwCTDMPerfIntervalEntry = _CpwCTDMPerfIntervalEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 6, 1)
)
cpwCTDMPerfIntervalEntry.setIndexNames(
    (0, "CISCO-IETF-PW-MIB", "cpwVcIndex"),
    (0, "CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerfIntervalNumber"),
)
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalEntry.setDescription("An entry in this table is created by the agent for every cpwCTDMPerfCurrentEntry that is 15 minutes old. The contents of the Current entry are copied to the new entry here. The Current entry, then resets its counts to zero for the next current 15 minute interval.")
_CpwCTDMPerfIntervalNumber_Type = Unsigned32
_CpwCTDMPerfIntervalNumber_Object = MibTableColumn
cpwCTDMPerfIntervalNumber = _CpwCTDMPerfIntervalNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 6, 1, 1),
    _CpwCTDMPerfIntervalNumber_Type()
)
cpwCTDMPerfIntervalNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalNumber.setDescription("This object indicates a number (normally between 1 and 96 to cover a 24 hour period) which identifies the interval for which the set of statistics is available. The interval identified by 1 is the most recently completed 15 minute interval, and the interval identified by N is the interval immediately preceding the one identified by N-1. The minimum range of N is 1 through 4.The default range is 1 through 32. The maximum value of N is 1 through 96.")
_CpwCTDMPerfIntervalValidData_Type = TruthValue
_CpwCTDMPerfIntervalValidData_Object = MibTableColumn
cpwCTDMPerfIntervalValidData = _CpwCTDMPerfIntervalValidData_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 6, 1, 2),
    _CpwCTDMPerfIntervalValidData_Type()
)
cpwCTDMPerfIntervalValidData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalValidData.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalValidData.setDescription("This variable indicates if the data for this interval is valid.")


class _CpwCTDMPerfIntervalDuration_Type(Unsigned32):
    """Custom type cpwCTDMPerfIntervalDuration based on Unsigned32"""
    defaultValue = 900


_CpwCTDMPerfIntervalDuration_Type.__name__ = "Unsigned32"
_CpwCTDMPerfIntervalDuration_Object = MibTableColumn
cpwCTDMPerfIntervalDuration = _CpwCTDMPerfIntervalDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 6, 1, 3),
    _CpwCTDMPerfIntervalDuration_Type()
)
cpwCTDMPerfIntervalDuration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalDuration.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalDuration.setUnits("seconds")
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalDuration.setDescription("The duration of a particular interval in seconds. Adjustments in the system's time-of-day clock, may cause the interval to be greater or less than, the normal value. Therefore this actual interval value is provided.")
_CpwCTDMPerfIntervalMissingPkts_Type = PerfIntervalCount
_CpwCTDMPerfIntervalMissingPkts_Object = MibTableColumn
cpwCTDMPerfIntervalMissingPkts = _CpwCTDMPerfIntervalMissingPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 6, 1, 4),
    _CpwCTDMPerfIntervalMissingPkts_Type()
)
cpwCTDMPerfIntervalMissingPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalMissingPkts.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalMissingPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalMissingPkts.setDescription("Number of missing packets (as detected via control word sequence number gaps).")
_CpwCTDMPerfIntervalPktsReOrder_Type = PerfIntervalCount
_CpwCTDMPerfIntervalPktsReOrder_Object = MibTableColumn
cpwCTDMPerfIntervalPktsReOrder = _CpwCTDMPerfIntervalPktsReOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 6, 1, 5),
    _CpwCTDMPerfIntervalPktsReOrder_Type()
)
cpwCTDMPerfIntervalPktsReOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalPktsReOrder.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalPktsReOrder.setUnits("packets")
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalPktsReOrder.setDescription("Number of packets detected out of sequence (via control word sequence number), but successfully re-ordered.")
_CpwCTDMPerfIntervalJtrBfrUnderruns_Type = PerfIntervalCount
_CpwCTDMPerfIntervalJtrBfrUnderruns_Object = MibTableColumn
cpwCTDMPerfIntervalJtrBfrUnderruns = _CpwCTDMPerfIntervalJtrBfrUnderruns_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 6, 1, 6),
    _CpwCTDMPerfIntervalJtrBfrUnderruns_Type()
)
cpwCTDMPerfIntervalJtrBfrUnderruns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalJtrBfrUnderruns.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalJtrBfrUnderruns.setDescription("Number of times a packet needed to be played out and the jitter buffer was empty.")
_CpwCTDMPerfIntervalMisOrderDropped_Type = PerfIntervalCount
_CpwCTDMPerfIntervalMisOrderDropped_Object = MibTableColumn
cpwCTDMPerfIntervalMisOrderDropped = _CpwCTDMPerfIntervalMisOrderDropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 6, 1, 7),
    _CpwCTDMPerfIntervalMisOrderDropped_Type()
)
cpwCTDMPerfIntervalMisOrderDropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalMisOrderDropped.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalMisOrderDropped.setUnits("packets")
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalMisOrderDropped.setDescription("Number of packets detected out of order(via control word sequence numbers), and could not be re-ordered, or could not fit in the jitter buffer.")
_CpwCTDMPerfIntervalMalformedPkt_Type = PerfIntervalCount
_CpwCTDMPerfIntervalMalformedPkt_Object = MibTableColumn
cpwCTDMPerfIntervalMalformedPkt = _CpwCTDMPerfIntervalMalformedPkt_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 6, 1, 8),
    _CpwCTDMPerfIntervalMalformedPkt_Type()
)
cpwCTDMPerfIntervalMalformedPkt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalMalformedPkt.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalMalformedPkt.setUnits("packets")
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalMalformedPkt.setDescription("Number of packets detected with unexpected size, or bad headers' stack")
_CpwCTDMPerfIntervalESs_Type = PerfIntervalCount
_CpwCTDMPerfIntervalESs_Object = MibTableColumn
cpwCTDMPerfIntervalESs = _CpwCTDMPerfIntervalESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 6, 1, 9),
    _CpwCTDMPerfIntervalESs_Type()
)
cpwCTDMPerfIntervalESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalESs.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalESs.setUnits("seconds")
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalESs.setDescription("The counter associated with the number of Error Seconds encountered.")
_CpwCTDMPerfIntervalSESs_Type = PerfIntervalCount
_CpwCTDMPerfIntervalSESs_Object = MibTableColumn
cpwCTDMPerfIntervalSESs = _CpwCTDMPerfIntervalSESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 6, 1, 10),
    _CpwCTDMPerfIntervalSESs_Type()
)
cpwCTDMPerfIntervalSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalSESs.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalSESs.setDescription("The counter associated with the number of Severely Error Seconds encountered.")
_CpwCTDMPerfIntervalUASs_Type = PerfIntervalCount
_CpwCTDMPerfIntervalUASs_Object = MibTableColumn
cpwCTDMPerfIntervalUASs = _CpwCTDMPerfIntervalUASs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 6, 1, 11),
    _CpwCTDMPerfIntervalUASs_Type()
)
cpwCTDMPerfIntervalUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalUASs.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalUASs.setUnits("seconds")
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalUASs.setDescription("The counter associated with the number of Unavailable Seconds encountered.")
_CpwCTDMPerfIntervalFC_Type = PerfIntervalCount
_CpwCTDMPerfIntervalFC_Object = MibTableColumn
cpwCTDMPerfIntervalFC = _CpwCTDMPerfIntervalFC_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 6, 1, 12),
    _CpwCTDMPerfIntervalFC_Type()
)
cpwCTDMPerfIntervalFC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalFC.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalFC.setDescription("This object represents the number of TDM failure events. A failure event begins when the LOPS failure is declared, and ends when the failure is cleared. A failure event that begins in one period and ends in another period is counted only in the period in which it begins.")
_CpwCTDMPerf1DayIntervalTable_Object = MibTable
cpwCTDMPerf1DayIntervalTable = _CpwCTDMPerf1DayIntervalTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 7)
)
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalTable.setDescription("This table provides performance information per TDM PW similar to the cpwCTDMPerfIntervalTable above. However, these counters represent historical 1 day intervals up to one full month. The table consists of real time data, as such it is not persistence across re-boot.")
_CpwCTDMPerf1DayIntervalEntry_Object = MibTableRow
cpwCTDMPerf1DayIntervalEntry = _CpwCTDMPerf1DayIntervalEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 7, 1)
)
cpwCTDMPerf1DayIntervalEntry.setIndexNames(
    (0, "CISCO-IETF-PW-MIB", "cpwVcIndex"),
    (0, "CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerf1DayIntervalNumber"),
)
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalEntry.setDescription("An entry is created in this table by the agent for every entry in the cpwCTDMTable table.")
_CpwCTDMPerf1DayIntervalNumber_Type = Unsigned32
_CpwCTDMPerf1DayIntervalNumber_Object = MibTableColumn
cpwCTDMPerf1DayIntervalNumber = _CpwCTDMPerf1DayIntervalNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 7, 1, 1),
    _CpwCTDMPerf1DayIntervalNumber_Type()
)
cpwCTDMPerf1DayIntervalNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalNumber.setDescription("The number of interval, where 1 indicates current day measured period and 2 and above indicate previous days respectively")
_CpwCTDMPerf1DayIntervalValidData_Type = TruthValue
_CpwCTDMPerf1DayIntervalValidData_Object = MibTableColumn
cpwCTDMPerf1DayIntervalValidData = _CpwCTDMPerf1DayIntervalValidData_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 7, 1, 2),
    _CpwCTDMPerf1DayIntervalValidData_Type()
)
cpwCTDMPerf1DayIntervalValidData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalValidData.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalValidData.setDescription("This variable indicates if the data for this interval is valid.")
_CpwCTDMPerf1DayIntervalDuration_Type = Unsigned32
_CpwCTDMPerf1DayIntervalDuration_Object = MibTableColumn
cpwCTDMPerf1DayIntervalDuration = _CpwCTDMPerf1DayIntervalDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 7, 1, 3),
    _CpwCTDMPerf1DayIntervalDuration_Type()
)
cpwCTDMPerf1DayIntervalDuration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalDuration.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalDuration.setUnits("seconds")
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalDuration.setDescription("The duration of a particular interval in seconds, Adjustments in the system's time-of-day clock, may cause the interval to be greater or less than, the normal value. Therefore this actual interval value is provided.")
_CpwCTDMPerf1DayIntervalMissingPkts_Type = Counter32
_CpwCTDMPerf1DayIntervalMissingPkts_Object = MibTableColumn
cpwCTDMPerf1DayIntervalMissingPkts = _CpwCTDMPerf1DayIntervalMissingPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 7, 1, 4),
    _CpwCTDMPerf1DayIntervalMissingPkts_Type()
)
cpwCTDMPerf1DayIntervalMissingPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalMissingPkts.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalMissingPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalMissingPkts.setDescription("Number of missing packets (as detected via control word sequence number gaps).")
_CpwCTDMPerf1DayIntervalPktsReOrder_Type = Counter32
_CpwCTDMPerf1DayIntervalPktsReOrder_Object = MibTableColumn
cpwCTDMPerf1DayIntervalPktsReOrder = _CpwCTDMPerf1DayIntervalPktsReOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 7, 1, 5),
    _CpwCTDMPerf1DayIntervalPktsReOrder_Type()
)
cpwCTDMPerf1DayIntervalPktsReOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalPktsReOrder.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalPktsReOrder.setUnits("packets")
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalPktsReOrder.setDescription("Number of packets detected out of sequence (via control word sequence number), but successfully re-ordered.")
_CpwCTDMPerf1DayIntervalJtrBfrUnderruns_Type = Counter32
_CpwCTDMPerf1DayIntervalJtrBfrUnderruns_Object = MibTableColumn
cpwCTDMPerf1DayIntervalJtrBfrUnderruns = _CpwCTDMPerf1DayIntervalJtrBfrUnderruns_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 7, 1, 6),
    _CpwCTDMPerf1DayIntervalJtrBfrUnderruns_Type()
)
cpwCTDMPerf1DayIntervalJtrBfrUnderruns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalJtrBfrUnderruns.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalJtrBfrUnderruns.setDescription("Number of times a packet needed to be played out and the jitter buffer was empty.")
_CpwCTDMPerf1DayIntervalMisOrderDropped_Type = Counter32
_CpwCTDMPerf1DayIntervalMisOrderDropped_Object = MibTableColumn
cpwCTDMPerf1DayIntervalMisOrderDropped = _CpwCTDMPerf1DayIntervalMisOrderDropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 7, 1, 7),
    _CpwCTDMPerf1DayIntervalMisOrderDropped_Type()
)
cpwCTDMPerf1DayIntervalMisOrderDropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalMisOrderDropped.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalMisOrderDropped.setUnits("packets")
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalMisOrderDropped.setDescription("Number of packets detected out of order(via control word sequence numbers), and could not be re-ordered, or could not fit in the jitter buffer.")
_CpwCTDMPerf1DayIntervalMalformedPkt_Type = Counter32
_CpwCTDMPerf1DayIntervalMalformedPkt_Object = MibTableColumn
cpwCTDMPerf1DayIntervalMalformedPkt = _CpwCTDMPerf1DayIntervalMalformedPkt_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 7, 1, 8),
    _CpwCTDMPerf1DayIntervalMalformedPkt_Type()
)
cpwCTDMPerf1DayIntervalMalformedPkt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalMalformedPkt.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalMalformedPkt.setUnits("packets")
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalMalformedPkt.setDescription("Number of packets detected with unexpected size, or bad headers' stack.")
_CpwCTDMPerf1DayIntervalESs_Type = Counter32
_CpwCTDMPerf1DayIntervalESs_Object = MibTableColumn
cpwCTDMPerf1DayIntervalESs = _CpwCTDMPerf1DayIntervalESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 7, 1, 9),
    _CpwCTDMPerf1DayIntervalESs_Type()
)
cpwCTDMPerf1DayIntervalESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalESs.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalESs.setUnits("seconds")
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalESs.setDescription("The counter associated with the number of Error Seconds encountered.")
_CpwCTDMPerf1DayIntervalSESs_Type = Counter32
_CpwCTDMPerf1DayIntervalSESs_Object = MibTableColumn
cpwCTDMPerf1DayIntervalSESs = _CpwCTDMPerf1DayIntervalSESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 7, 1, 10),
    _CpwCTDMPerf1DayIntervalSESs_Type()
)
cpwCTDMPerf1DayIntervalSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalSESs.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalSESs.setUnits("seconds")
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalSESs.setDescription("The counter associated with the number of Severely Error Seconds.")
_CpwCTDMPerf1DayIntervalUASs_Type = Counter32
_CpwCTDMPerf1DayIntervalUASs_Object = MibTableColumn
cpwCTDMPerf1DayIntervalUASs = _CpwCTDMPerf1DayIntervalUASs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 7, 1, 11),
    _CpwCTDMPerf1DayIntervalUASs_Type()
)
cpwCTDMPerf1DayIntervalUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalUASs.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalUASs.setUnits("seconds")
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalUASs.setDescription("The counter associated with the number of UnAvailable Seconds. When first entering the UAS state, the number of SES To UAS is added to this object, then as each additional UAS occurs, this object increments by one.")
_CpwCTDMPerf1DayIntervalFC_Type = Counter32
_CpwCTDMPerf1DayIntervalFC_Object = MibTableColumn
cpwCTDMPerf1DayIntervalFC = _CpwCTDMPerf1DayIntervalFC_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 1, 7, 1, 12),
    _CpwCTDMPerf1DayIntervalFC_Type()
)
cpwCTDMPerf1DayIntervalFC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalFC.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalFC.setDescription("This object represents the number of TDM failure events. A failure event begins when the LOPS failure is declared, and ends when the failure is cleared.")
_CpwCTDMConformance_ObjectIdentity = ObjectIdentity
cpwCTDMConformance = _CpwCTDMConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 2)
)
_CpwCTDMGroups_ObjectIdentity = ObjectIdentity
cpwCTDMGroups = _CpwCTDMGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 2, 1)
)
_CpwCTDMCompliances_ObjectIdentity = ObjectIdentity
cpwCTDMCompliances = _CpwCTDMCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 2, 2)
)

# Managed Objects groups

cpwCTDMGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 2, 1, 1)
)
cpwCTDMGroup.setObjects(
      *(("CISCO-IETF-PW-TDM-MIB", "cpwCTDMRate"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMIfIndex"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCGenTDMCfgIndex"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCRelTDMCfgIndex"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMConfigError"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMTimeElapsed"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMValidIntervals"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMValidDayIntervals"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMCurrentIndications"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMLatchedIndications"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMLastEsTimeStamp"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMCfgIndexNext"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMCfgRowStatus"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMCfgConfErr"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMCfgPayloadSize"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMCfgPktReorder"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMCfgRtpHdrUsed"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMCfgJtrBfrDepth"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMCfgPayloadSuppression"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMCfgConsecPktsInSynch"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMCfgConsecMissPktsOutSynch"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMCfgSetUp2SynchTimeOut"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMCfgPktReplacePolicy"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMCfgAvePktLossTimeWindow"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMCfgExcessivePktLossThreshold"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMCfgAlarmThreshold"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMCfgClearAlarmThreshold"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMCfgMissingPktsToSes"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMCfgTimestampMode"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMCfgStorageType"))
)
if mibBuilder.loadTexts:
    cpwCTDMGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMGroup.setDescription("Collection of objects for basic TDM PW config and status.")

cpwCTDMPerfCurrentGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 2, 1, 2)
)
cpwCTDMPerfCurrentGroup.setObjects(
      *(("CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerfCurrentMissingPkts"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerfCurrentPktsReOrder"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerfCurrentJtrBfrUnderruns"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerfCurrentMisOrderDropped"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerfCurrentMalformedPkt"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerfCurrentESs"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerfCurrentSESs"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerfCurrentUASs"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerfCurrentFC"))
)
if mibBuilder.loadTexts:
    cpwCTDMPerfCurrentGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerfCurrentGroup.setDescription("Collection of current statistics objects for TDM PWs.")

cpwCTDMPerfIntervalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 2, 1, 3)
)
cpwCTDMPerfIntervalGroup.setObjects(
      *(("CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerfIntervalValidData"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerfIntervalDuration"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerfIntervalMissingPkts"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerfIntervalPktsReOrder"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerfIntervalJtrBfrUnderruns"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerfIntervalMisOrderDropped"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerfIntervalMalformedPkt"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerfIntervalESs"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerfIntervalSESs"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerfIntervalUASs"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerfIntervalFC"))
)
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerfIntervalGroup.setDescription("Collection of Interval statistics objects for TDM PWs.")

cpwCTDMPerf1DayIntervalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 2, 1, 4)
)
cpwCTDMPerf1DayIntervalGroup.setObjects(
      *(("CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerf1DayIntervalValidData"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerf1DayIntervalDuration"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerf1DayIntervalMissingPkts"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerf1DayIntervalPktsReOrder"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerf1DayIntervalJtrBfrUnderruns"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerf1DayIntervalMisOrderDropped"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerf1DayIntervalMalformedPkt"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerf1DayIntervalESs"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerf1DayIntervalSESs"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerf1DayIntervalUASs"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerf1DayIntervalFC"))
)
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpwCTDMPerf1DayIntervalGroup.setDescription("Collection of Daily statistics objects for TDM PWs.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cpwTDMModuleCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 131, 2, 2, 1)
)
cpwTDMModuleCompliance.setObjects(
      *(("CISCO-IETF-PW-TDM-MIB", "cpwCTDMGroup"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerfCurrentGroup"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerfIntervalGroup"),
        ("CISCO-IETF-PW-TDM-MIB", "cpwCTDMPerf1DayIntervalGroup"))
)
if mibBuilder.loadTexts:
    cpwTDMModuleCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpwTDMModuleCompliance.setDescription("The compliance statement for agent that support TDM PW over PSN operation.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IETF-PW-TDM-MIB",
    **{"CpwTDMCfgIndex": CpwTDMCfgIndex,
       "cpwCTDMMIB": cpwCTDMMIB,
       "cpwCTDMNotifications": cpwCTDMNotifications,
       "cpwCTDMObjects": cpwCTDMObjects,
       "cpwCTDMTable": cpwCTDMTable,
       "cpwCTDMEntry": cpwCTDMEntry,
       "cpwCTDMRate": cpwCTDMRate,
       "cpwCTDMIfIndex": cpwCTDMIfIndex,
       "cpwCGenTDMCfgIndex": cpwCGenTDMCfgIndex,
       "cpwCRelTDMCfgIndex": cpwCRelTDMCfgIndex,
       "cpwCTDMConfigError": cpwCTDMConfigError,
       "cpwCTDMTimeElapsed": cpwCTDMTimeElapsed,
       "cpwCTDMValidIntervals": cpwCTDMValidIntervals,
       "cpwCTDMValidDayIntervals": cpwCTDMValidDayIntervals,
       "cpwCTDMCurrentIndications": cpwCTDMCurrentIndications,
       "cpwCTDMLatchedIndications": cpwCTDMLatchedIndications,
       "cpwCTDMLastEsTimeStamp": cpwCTDMLastEsTimeStamp,
       "cpwCTDMCfgIndexNext": cpwCTDMCfgIndexNext,
       "cpwCTDMCfgTable": cpwCTDMCfgTable,
       "cpwCTDMCfgEntry": cpwCTDMCfgEntry,
       "cpwCTDMCfgIndex": cpwCTDMCfgIndex,
       "cpwCTDMCfgConfErr": cpwCTDMCfgConfErr,
       "cpwCTDMCfgPayloadSize": cpwCTDMCfgPayloadSize,
       "cpwCTDMCfgPktReorder": cpwCTDMCfgPktReorder,
       "cpwCTDMCfgRtpHdrUsed": cpwCTDMCfgRtpHdrUsed,
       "cpwCTDMCfgJtrBfrDepth": cpwCTDMCfgJtrBfrDepth,
       "cpwCTDMCfgPayloadSuppression": cpwCTDMCfgPayloadSuppression,
       "cpwCTDMCfgConsecPktsInSynch": cpwCTDMCfgConsecPktsInSynch,
       "cpwCTDMCfgConsecMissPktsOutSynch": cpwCTDMCfgConsecMissPktsOutSynch,
       "cpwCTDMCfgSetUp2SynchTimeOut": cpwCTDMCfgSetUp2SynchTimeOut,
       "cpwCTDMCfgPktReplacePolicy": cpwCTDMCfgPktReplacePolicy,
       "cpwCTDMCfgAvePktLossTimeWindow": cpwCTDMCfgAvePktLossTimeWindow,
       "cpwCTDMCfgExcessivePktLossThreshold": cpwCTDMCfgExcessivePktLossThreshold,
       "cpwCTDMCfgAlarmThreshold": cpwCTDMCfgAlarmThreshold,
       "cpwCTDMCfgClearAlarmThreshold": cpwCTDMCfgClearAlarmThreshold,
       "cpwCTDMCfgMissingPktsToSes": cpwCTDMCfgMissingPktsToSes,
       "cpwCTDMCfgTimestampMode": cpwCTDMCfgTimestampMode,
       "cpwCTDMCfgStorageType": cpwCTDMCfgStorageType,
       "cpwCTDMCfgRowStatus": cpwCTDMCfgRowStatus,
       "cpwCTDMPerfCurrentTable": cpwCTDMPerfCurrentTable,
       "cpwCTDMPerfCurrentEntry": cpwCTDMPerfCurrentEntry,
       "cpwCTDMPerfCurrentMissingPkts": cpwCTDMPerfCurrentMissingPkts,
       "cpwCTDMPerfCurrentPktsReOrder": cpwCTDMPerfCurrentPktsReOrder,
       "cpwCTDMPerfCurrentJtrBfrUnderruns": cpwCTDMPerfCurrentJtrBfrUnderruns,
       "cpwCTDMPerfCurrentMisOrderDropped": cpwCTDMPerfCurrentMisOrderDropped,
       "cpwCTDMPerfCurrentMalformedPkt": cpwCTDMPerfCurrentMalformedPkt,
       "cpwCTDMPerfCurrentESs": cpwCTDMPerfCurrentESs,
       "cpwCTDMPerfCurrentSESs": cpwCTDMPerfCurrentSESs,
       "cpwCTDMPerfCurrentUASs": cpwCTDMPerfCurrentUASs,
       "cpwCTDMPerfCurrentFC": cpwCTDMPerfCurrentFC,
       "cpwCTDMPerfIntervalTable": cpwCTDMPerfIntervalTable,
       "cpwCTDMPerfIntervalEntry": cpwCTDMPerfIntervalEntry,
       "cpwCTDMPerfIntervalNumber": cpwCTDMPerfIntervalNumber,
       "cpwCTDMPerfIntervalValidData": cpwCTDMPerfIntervalValidData,
       "cpwCTDMPerfIntervalDuration": cpwCTDMPerfIntervalDuration,
       "cpwCTDMPerfIntervalMissingPkts": cpwCTDMPerfIntervalMissingPkts,
       "cpwCTDMPerfIntervalPktsReOrder": cpwCTDMPerfIntervalPktsReOrder,
       "cpwCTDMPerfIntervalJtrBfrUnderruns": cpwCTDMPerfIntervalJtrBfrUnderruns,
       "cpwCTDMPerfIntervalMisOrderDropped": cpwCTDMPerfIntervalMisOrderDropped,
       "cpwCTDMPerfIntervalMalformedPkt": cpwCTDMPerfIntervalMalformedPkt,
       "cpwCTDMPerfIntervalESs": cpwCTDMPerfIntervalESs,
       "cpwCTDMPerfIntervalSESs": cpwCTDMPerfIntervalSESs,
       "cpwCTDMPerfIntervalUASs": cpwCTDMPerfIntervalUASs,
       "cpwCTDMPerfIntervalFC": cpwCTDMPerfIntervalFC,
       "cpwCTDMPerf1DayIntervalTable": cpwCTDMPerf1DayIntervalTable,
       "cpwCTDMPerf1DayIntervalEntry": cpwCTDMPerf1DayIntervalEntry,
       "cpwCTDMPerf1DayIntervalNumber": cpwCTDMPerf1DayIntervalNumber,
       "cpwCTDMPerf1DayIntervalValidData": cpwCTDMPerf1DayIntervalValidData,
       "cpwCTDMPerf1DayIntervalDuration": cpwCTDMPerf1DayIntervalDuration,
       "cpwCTDMPerf1DayIntervalMissingPkts": cpwCTDMPerf1DayIntervalMissingPkts,
       "cpwCTDMPerf1DayIntervalPktsReOrder": cpwCTDMPerf1DayIntervalPktsReOrder,
       "cpwCTDMPerf1DayIntervalJtrBfrUnderruns": cpwCTDMPerf1DayIntervalJtrBfrUnderruns,
       "cpwCTDMPerf1DayIntervalMisOrderDropped": cpwCTDMPerf1DayIntervalMisOrderDropped,
       "cpwCTDMPerf1DayIntervalMalformedPkt": cpwCTDMPerf1DayIntervalMalformedPkt,
       "cpwCTDMPerf1DayIntervalESs": cpwCTDMPerf1DayIntervalESs,
       "cpwCTDMPerf1DayIntervalSESs": cpwCTDMPerf1DayIntervalSESs,
       "cpwCTDMPerf1DayIntervalUASs": cpwCTDMPerf1DayIntervalUASs,
       "cpwCTDMPerf1DayIntervalFC": cpwCTDMPerf1DayIntervalFC,
       "cpwCTDMConformance": cpwCTDMConformance,
       "cpwCTDMGroups": cpwCTDMGroups,
       "cpwCTDMGroup": cpwCTDMGroup,
       "cpwCTDMPerfCurrentGroup": cpwCTDMPerfCurrentGroup,
       "cpwCTDMPerfIntervalGroup": cpwCTDMPerfIntervalGroup,
       "cpwCTDMPerf1DayIntervalGroup": cpwCTDMPerf1DayIntervalGroup,
       "cpwCTDMCompliances": cpwCTDMCompliances,
       "cpwTDMModuleCompliance": cpwTDMModuleCompliance}
)
