# SNMP MIB module (CISCO-PFR-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-PFR-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:56:08 2026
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

(CiscoPdProtocolIndex,) = mibBuilder.importSymbols(
    "CISCO-NBAR-PROTOCOL-DISCOVERY-MIB",
    "CiscoPdProtocolIndex")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(CiscoPort,
 InterfaceIndexOrZero) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoPort",
    "InterfaceIndexOrZero")

(DscpOrAny,) = mibBuilder.importSymbols(
    "DIFFSERV-DSCP-TC",
    "DscpOrAny")

(CounterBasedGauge64,) = mibBuilder.importSymbols(
    "HCNUM-TC",
    "CounterBasedGauge64")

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

(DateAndTime,
 DisplayString,
 PhysAddress,
 RowStatus,
 StorageType,
 TextualConvention,
 TimeInterval,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TimeInterval",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoPfrMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 772)
)
if mibBuilder.loadTexts:
    ciscoPfrMIB.setRevisions(
        ("2012-11-13 00:00",
         "2011-04-04 00:00")
    )
if mibBuilder.loadTexts:
    ciscoPfrMIB.setLastUpdated("201211130000Z")
if mibBuilder.loadTexts:
    ciscoPfrMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoPfrMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-pfr@cisco.com")
if mibBuilder.loadTexts:
    ciscoPfrMIB.setDescription("This MIB module defines objects that describe Performance Routing (PfR). Standard routing protocols base routing decisions on reachability and the number of hops between the source and destination networks. PfR collects and analyzes other performance data, such as delay, loss, jitter, MOS, and link utilization, which allows it to make routing decisions based on policies defined by the network administrator. Glossary ======== PfR Performance Routing. MC PfR Master Controller. BR PfR Border Router. DRIP Dynamic Router Interaction Protocol. TC PfR Traffic Class. IPSLA IP Service Level Agreement (active probing). Exit PfR external interface. Link Group PfR logical grouping of exits to narrow down potential exits for a TC to use. Cost Minimization PfR feature that assigns costs to exits and minimizes the overall monetary cost for a TC Rollup Data collection for monetary cost calculation for all available exits. DSCP Diff-Serv Control Point. PfR Policy Global PfR policy defined under PfR master. TC policy defined under PfR map. PfR Map Container for a PfR policy. MOS Mean opinion score PBR Policy based routing. PBR uses route map to enforce the routing decision made by PfR. PfR Elements ============ A PfR system consists of a Master Controller (MC) and one or more Border Routers (BRs). The MC is a hardware or software entity that is not in the data path. A BR is a software entity in the data path, typically running on an edge router. The MC and BRs communicate with each other over a socket interface using the Dynamic Router Interaction Protocol (DRIP). The MC sends commands to the BRs related to PfR Policies and the monitoring of PfR traffic classes (TCs). The BRs send performance data gathered using either 'passive data' provided by NetFlow, 'active data' provided by sending artificial probes that are created using IPSLA APIs, or both, depending on the PfR policies configured on the MC. This MIB module describes a MC object as a single row in the cpfrMCTable and the BR object as a single row in the cpfrBRTable. PfR Exits ========= A PfR system must have at least two interfaces (i.e., exits) configured as 'external interfaces' over which a TC's destination network is reachable in order for PfR to function. These two exits can be on the same BR or on different BRs. +------+ +------+ |----> Exit 1 | MC | ---- | BR | ---- | +------+ +------+ |----> Exit 2 **** OR **** +------+ | ---- | BR | ----> Exit 1 +------+ | +------+ | MC | ---- | +------+ | +------+ | ---- | BR | ----> Exit 2 +------+ PfR can assign these exits to different PfR Link Groups. A PfR exit can be in at most three Link Groups at one time. (See 'PfR Policies' below). This MIB module describes a PfR exit as a single row in the cpfrExitTable and a cost minimization policy of an exit as a single row of the cpfrExitCostTierTable. PfR Traffic Classes =================== A traffic class is a generic term for a set of traffic flows coming into or going out of a network that have a common characteristic, such as destination address, source address, application, or DSCP value. The simplest form of a TC is 'all traffic going to the same destination prefix'. Additional parameters defines more specific TCs. PfR monitors the TCs that are specified either by enabling PfR learn mode or by direct configuration in a PfR map. PfR can learn TCs with the highest throughput, with the highest delay, with a destination address inside the PfR network, or TCs that matches a configured PfR Learn List. The BRs use iBGP to obtain information about 'inside TCs'. A PfR map specifies TCs to which the policy applies by configuring match clause. This MIB module describes a PfR TC as a single row in the cpfrTrafficClassTable and current status of a TC as a single row of the cpfrTrafficClassStatusTable, and performance metrics gathered for a specific TC as a single row of the cpfrTrafficClassMetricsTable. PfR Policies ============ A PfR policy describes the performance metrics the router is to gather, how to gather these metrics, how frequently it should gather these metrics, and how these metrics influence routing decisions. Once enabled, PfR provides a global default PfR policy. A PfR policy can be configured to use one link group as a 'primary' and one as a 'fallback' link group. If PfR determines that a TC has gone 'Out of Policy' based on the current PfR policy, it attempts to move the TC to an exit in the same primary link group, and only moves it to an exit in the fallback link group, if configured, if no exit in the primary link group is 'In Policy'. This MIB module describes a PfR map policy in a single row of the cpfrMapTable and a match clause configured for a specific PfR map as a single row of the cpfrMatchTable.")


# Types definitions


# TEXTUAL-CONVENTIONS



class PfrMetricPolicyType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("relative", 1),
          ("threshold", 2))
    )

    if mibBuilder.loadTexts:
        description = "'relative' Relative percentage is used. 'threshold' Maximum threshold is used."


class PfrLastUncontrolReason(TextualConvention, Integer32):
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
              36,
              37,
              38,
              39,
              40,
              41,
              42,
              43,
              44,
              45,
              46,
              47,
              48,
              49,
              50,
              51,
              52,
              53,
              54,
              55,
              56,
              57,
              58,
              59,
              60,
              61)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("activatingUnsedFcdTgt", 2),
          ("ifaceDown", 3),
          ("newProbeTargetAssigned", 4),
          ("newTargetAssigned", 5),
          ("borderDown", 6),
          ("uncontrolNonOptimizedPfx", 7),
          ("recontrolNull0Pfx", 8),
          ("recontrolSinkHolePfx", 9),
          ("modeRouteChange", 10),
          ("pfxEnabled", 11),
          ("uncontrolModeMonitorChange", 12),
          ("insideEnabled", 13),
          ("forcedNextHop", 14),
          ("forwardToNull0", 15),
          ("clearOnePfx", 16),
          ("clearOneTc", 17),
          ("grantUpdated", 18),
          ("tcInFastMode", 19),
          ("pbrBRTopologyChange", 20),
          ("pfrReqNotMet", 21),
          ("probeFrequencyChange", 22),
          ("fcdTgtAssRemMod", 23),
          ("policyChangedAddedNewFcdProbeTgt", 24),
          ("usingFcdTgtNow", 25),
          ("firstTargetWithDscpAdded", 26),
          ("usingLmNow", 27),
          ("lastTargetWithDscpRemoved", 28),
          ("couldntMonitor", 29),
          ("couldntControl", 30),
          ("applControlOnBrFailed", 31),
          ("allProtoCouldNtControl", 32),
          ("excludePfxFailed", 33),
          ("ipflowRestFailed", 34),
          ("couldntExclude", 35),
          ("dontDowngradeAllEntrances", 36),
          ("maxDownGrade", 37),
          ("cantSelectEntrances", 38),
          ("unhandledOopReasonInChooseExit", 39),
          ("oopModeSelectExitGood", 40),
          ("couldntFindBestExitInAllLinkGrps", 41),
          ("couldntFindBestExit", 42),
          ("failedToControlRoute", 43),
          ("endOfProbing", 44),
          ("retryForcedNextHop", 45),
          ("noStatusInPfxTimeout", 46),
          ("couldntChooseExitInPfxTimeout", 47),
          ("inconsistentView", 48),
          ("unableToSendControlMsg", 49),
          ("nbarIdStateUpdated", 50),
          ("controledExitIsNotCurrent", 51),
          ("exitMisMatch", 52),
          ("newExitWhileInpolicy", 53),
          ("unknownExit", 54),
          ("controlledExitIsNotCurrForUpd", 55),
          ("couldntControlPasPfxInSpecMode", 56),
          ("remoteStatsNotFound", 57),
          ("nbarInternalIfAddedRemoved", 58),
          ("noPassiveData", 59),
          ("probeNumPktsChanged", 60),
          ("last", 61))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention denotes all types of uncontrol reasons that causes PfR to uncontrol a TC. 'none' TC is uncontrolled due to unknown reasons. 'activatingUnsedFcdTgt' TC is uncontrolled due to activating an unused forced target. 'ifaceDown' TC is uncontrolled due to an interface down. 'newProbeTargetAssigned' TC is uncontrolled due to newly assigned probe targets. 'newTargetAssigned' TC is uncontrolled due to newly assigned targets. 'borderDown' TC is uncontrolled due to BR down. 'uncontrolNonOptimizedPfx' TC is uncontrolled due to uncontrolled non optimized prefixes. 'recontrolNull0Pfx' TC is uncontrolled due to recontrolling a null0 prefix. 'recontrolSinkHolePfx' TC is uncontrolled due to recontrolling a sink hole prefix. 'modeRouteChange' TC is uncontrolled due to route mode change. 'pfxEnabled' TC is uncontrolled due to prefix enabled. 'uncontrolModeMonitorChange' TC is uncontrolled due to monitor mode change. 'insideEnabled' TC is uncontrolled due to inside prefix learn enabled. 'forcedNextHop' TC is uncontrolled due to forced next hop configured. 'forwardToNull0' TC is uncontrolled since TCs are forwarded to null0 interfaces. 'clearOnePfx' TC is uncontrolled due to clearing one prefix. 'clearOneTc' TC is uncontrolled due to clearing one TC. 'grantUpdated' TC is uncontrolled due to granted update. 'tcInFastMode' TC is uncontrolled due to TC in fast mode. 'pbrBRTopologyChange' TC is uncontrolled due to BR topology change when PBR is met. 'pfrReqNotMet' TC is uncontrolled since PfR requests are not met. 'probeFrequencyChange' TC is uncontrolled due to probe frequency change. 'fcdTgtAssRemMod' TC is uncontrolled due to assigned force target removed. 'policyChangedAddedNewFcdProbeTgt' TC is uncontrolled due to newly added forced probe target. 'usingFcdTgtNow' TC is uncontrolled due to starting using forced target. 'firstTargetWithDscpAdded' TC is uncontrolled due to newly added target with DSCP. 'lastTargetWithDscpRemoved' TC is uncontrolled due to last target with DSCP removed. 'couldntMonitor' TC is uncontrolled since PfR could not monitor it. 'couldntControl' TC is uncontrolled since PfR could not control it. 'applControlOnBrFailed' TC is uncontrolled since PfR could not control an application. 'allProtoCouldNtControl' TC is uncontrolled since control attempts by all protocols fail. 'excludePfxFailed' TC is uncontrolled due to failing excluding a prefix. 'ipflowRestFailed' TC is uncontrolled due to ip flow reset failure. 'couldntExclude' TC is uncontrolled due to failing excluding prefixes. 'dontDowngradeAllEntrances' TC is uncontrolled due to no downgrade all entrance. 'maxDownGrade' TC is uncontrolled due to maximizing downgrade. 'cantSelectEntrances' TC is uncontrolled since PfR cannot select entrances. 'unhandledOopReasonInChooseExit' TC is uncontrolled due to unhandled out of policy reason when choosing exit. 'oopModeSelectExitGood' TC is uncontrolled due to out of policy when selecting good exit. 'couldntFindBestExitInAllLinkGrps' TC is uncontrolled since PfR could not find best exit in all linkgroups. 'couldntFindBestExit' TC is uncontrolled since PfR could not find best exit. 'failedToControlRoute' TC is uncontrolled due to route control failure. 'endOfProbing' TC is uncontrolled due to the end of active probing. 'retryForcedNextHop' TC is uncontrolled due to retrying forced next hop. 'noStatusInPfxTimeout' TC is uncontrolled due to missing status before the time is out for controlling a prefix. 'couldntChooseExitInPfxTimeout' TC is uncontrolled since PfR could not choose exit before the time is out for controlling a prefix. 'unableToSendControlMsg' TC is uncontrolled since control messages could not be sent out. 'nbarIdStateUpdated' TC is uncontrolled due to nbar state update failure. 'exitMisMatch' TC is uncontrolled due to exit mismatch. 'unknownExit' TC is uncontrolled due to unknown exits. 'newExitWhileInpolicy' TC is uncontrolled due to new exit appearance. 'couldntControlPasPfxInSpecMode' TC is uncontrolled since PfR could not control passive prefixes in specific mode. 'remoteStatsNotFound' TC is uncontrolled due to unclear remote statistic data. 'nbarInternalIfAddedRemoved' TC is uncontrolled since NBAR internal interface is added or removed. 'noPassiveData' TC is uncontrolled due to lack of passive data. 'probeNumPktsChanged' TC is uncontrolled due to the number of probing packets changed."


class PfRMasterControllerIndex(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention denotes an arbitrary integer-value that uniquely identifies a MC instance."


class PfrBorderRouterIndex(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention denotes an arbitrary integer-value that uniquely identifies a BR instance."


class PfrExitIndex(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention denotes an arbitrary integer-value that uniquely identifies an Exit instance."


class PfrMapIndex(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention denotes an arbitrary integer-value that uniquely identifies a PfR map instance."


class PfrMapPolicyIndex(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention denotes an arbitrary integer-value that uniquely identifies a PfR policy instance of a PfR map."


class PfrMapIndexOrZero(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention is an extension of the PfrMapIndex convention. This extension permits the additional value of zero. The value zero is object-specific and must therefore be defined as part of the description of any object which uses this syntax."


class PfrLearnListIndex(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention denotes an arbitrary integer-value that uniquely identifies a learn list instance."


class PfrLearnListIndexOrZero(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention is an extension of the PfrLearnListIndex convention. This extension permits the additional value of zero. The value zero is object-specific and must therefore be defined as part of the description of any object which uses this syntax."


class PfrResolvePolicyType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("none", 0),
          ("cost", 1),
          ("delay", 2),
          ("jitter", 3),
          ("loss", 4),
          ("mos", 5),
          ("range", 6),
          ("utilization", 7))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention denotes the type of resolver policies supported by PfR. 'cost' The resolver policy is based on routing cost. 'delay' The resolver policy is based on routing delay. 'jitter' The resolver policy is based on jitter. 'loss' The resolver policy is based on packet loss. 'mos' The resolver policy is based on MOS."


# MIB Managed Objects in the order of their OIDs

_CiscoPfrMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoPfrMIBNotifs = _CiscoPfrMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 0)
)
_CiscoPfrMIBObjects_ObjectIdentity = ObjectIdentity
ciscoPfrMIBObjects = _CiscoPfrMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1)
)
_CpfrMCTable_Object = MibTable
cpfrMCTable = _CpfrMCTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 1)
)
if mibBuilder.loadTexts:
    cpfrMCTable.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMCTable.setDescription("This table lists the MC instances created by the system.")
_CpfrMCEntry_Object = MibTableRow
cpfrMCEntry = _CpfrMCEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 1, 1)
)
cpfrMCEntry.setIndexNames(
    (0, "CISCO-PFR-MIB", "cpfrMCIndex"),
)
if mibBuilder.loadTexts:
    cpfrMCEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMCEntry.setDescription("An entry describing the configuration and status of one PfR MC. A simple device may only support a single MC, where a more sophisticate device may support more than one MC. A peer SNMP entity may create a MC by setting an instance of cpfrMCRowStatus to 'createAndWait' or 'createAndGo'. Observe that an implementation that does not support these option must specify these limitations in an agent capability statement. Other management entities (e.g., the local console) may create a MC. In these cases, the system must automatically create a row in the cpfrMCTable. A peer SNMP entity may destroy a MC by setting the corresponding instance of cpfrMCRowStatus to 'destroy'. Observe that an implementation that does not support this option must specify this limitation in an agent capability statement. Other management entities may destroy a MC. In these cases, the system must automatically destroy the corresponding row in the cpfrMCTable.")
_CpfrMCIndex_Type = PfRMasterControllerIndex
_CpfrMCIndex_Object = MibTableColumn
cpfrMCIndex = _CpfrMCIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 1, 1, 1),
    _CpfrMCIndex_Type()
)
cpfrMCIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpfrMCIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMCIndex.setDescription("This object indicates an arbitrary integer-value that uniquely identifies a PfR MC.")


class _CpfrMCStorageType_Type(StorageType):
    """Custom type cpfrMCStorageType based on StorageType"""
    defaultValue = 3


_CpfrMCStorageType_Type.__name__ = "StorageType"
_CpfrMCStorageType_Object = MibTableColumn
cpfrMCStorageType = _CpfrMCStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 1, 1, 2),
    _CpfrMCStorageType_Type()
)
cpfrMCStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMCStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMCStorageType.setDescription("This object specifies the memory realization of the row. The following columnar objects are allowed to be writable when the storageType of this entry is permanent(4): cpfrMCMapIndex, cpfrMCKeepAliveTimer, cpfrMCMaxPrefixTotal, cpfrMCMaxPrefixLearn, cpfrMCMaxRangeReceivePercent, cpfrMCMaxRangeUtilPercentMax, cpfrMCPortNumber, cpfrMCTracerouteProbeDelay, cpfrMCRsvpPostDialDelay, cpfrMCRsvpSignalingRetries, cpfrMCNetflowExporter, cpfrMCAdminStatus.")
_CpfrMCRowStatus_Type = RowStatus
_CpfrMCRowStatus_Object = MibTableColumn
cpfrMCRowStatus = _CpfrMCRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 1, 1, 3),
    _CpfrMCRowStatus_Type()
)
cpfrMCRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMCRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMCRowStatus.setDescription("This object specifies the status of a row in the MC table. The following columnar objects must be valid in order to transition the row to the active state: None. The following columnar objects can be modified when the row is in the active state: None")


class _CpfrMCMapIndex_Type(PfrMapIndexOrZero):
    """Custom type cpfrMCMapIndex based on PfrMapIndexOrZero"""
    defaultValue = 0


_CpfrMCMapIndex_Type.__name__ = "PfrMapIndexOrZero"
_CpfrMCMapIndex_Object = MibTableColumn
cpfrMCMapIndex = _CpfrMCMapIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 1, 1, 4),
    _CpfrMCMapIndex_Type()
)
cpfrMCMapIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMCMapIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMCMapIndex.setDescription("This object indicates a set of PfR policy map entries in cpfrMapTable associated with the MC. A value of zero indicates that there is no policy map associated with the MC and that the values in the default policy should be used for all TCs. The peer SNMP entity can retrieve this value and retrieve the cpfrMapEntry rows indexed by this value to understand the PfR policies. Alternatively the peer SNMP entity can assign the value of pfrMapIndex to this object to associate a set of policies to MC.")


class _CpfrMCKeepAliveTimer_Type(Unsigned32):
    """Custom type cpfrMCKeepAliveTimer based on Unsigned32"""
    defaultValue = 5

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrMCKeepAliveTimer_Type.__name__ = "Unsigned32"
_CpfrMCKeepAliveTimer_Object = MibTableColumn
cpfrMCKeepAliveTimer = _CpfrMCKeepAliveTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 1, 1, 5),
    _CpfrMCKeepAliveTimer_Type()
)
cpfrMCKeepAliveTimer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMCKeepAliveTimer.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMCKeepAliveTimer.setUnits("seconds")
if mibBuilder.loadTexts:
    cpfrMCKeepAliveTimer.setDescription("This object specifies the value of the PfR keepalive timer. The MC sends keepalive packets to BRs to maintain connectivity between the MC and the BR. If the MC does not receive keepalive packets from a BR before the keepalive timer expires and this situation happens three times in a row, then the MC will not maintain the connection.")


class _CpfrMCMaxPrefixTotal_Type(Unsigned32):
    """Custom type cpfrMCMaxPrefixTotal based on Unsigned32"""
    defaultValue = 5000

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrMCMaxPrefixTotal_Type.__name__ = "Unsigned32"
_CpfrMCMaxPrefixTotal_Object = MibTableColumn
cpfrMCMaxPrefixTotal = _CpfrMCMaxPrefixTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 1, 1, 6),
    _CpfrMCMaxPrefixTotal_Type()
)
cpfrMCMaxPrefixTotal.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMCMaxPrefixTotal.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMCMaxPrefixTotal.setUnits("prefixes")
if mibBuilder.loadTexts:
    cpfrMCMaxPrefixTotal.setDescription("This object specifies the maximum number of prefixes that a PfR MC will monitor. Limiting the number of prefixes a MC will monitor and learn reduces memory and system resource consumption.")


class _CpfrMCMaxPrefixLearn_Type(Unsigned32):
    """Custom type cpfrMCMaxPrefixLearn based on Unsigned32"""
    defaultValue = 2500

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrMCMaxPrefixLearn_Type.__name__ = "Unsigned32"
_CpfrMCMaxPrefixLearn_Object = MibTableColumn
cpfrMCMaxPrefixLearn = _CpfrMCMaxPrefixLearn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 1, 1, 7),
    _CpfrMCMaxPrefixLearn_Type()
)
cpfrMCMaxPrefixLearn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMCMaxPrefixLearn.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMCMaxPrefixLearn.setUnits("prefixes")
if mibBuilder.loadTexts:
    cpfrMCMaxPrefixLearn.setDescription("This object specifies the maximum number of prefixes that a PfR MC will learn.")


class _CpfrMCEntranceLinksMaxUtil_Type(Unsigned32):
    """Custom type cpfrMCEntranceLinksMaxUtil based on Unsigned32"""
    defaultValue = 20

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CpfrMCEntranceLinksMaxUtil_Type.__name__ = "Unsigned32"
_CpfrMCEntranceLinksMaxUtil_Object = MibTableColumn
cpfrMCEntranceLinksMaxUtil = _CpfrMCEntranceLinksMaxUtil_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 1, 1, 8),
    _CpfrMCEntranceLinksMaxUtil_Type()
)
cpfrMCEntranceLinksMaxUtil.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMCEntranceLinksMaxUtil.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMCEntranceLinksMaxUtil.setUnits("percent")
if mibBuilder.loadTexts:
    cpfrMCEntranceLinksMaxUtil.setDescription("This object specifies the maximum utilization threshold of incoming traffic that can be transmitted over a PfR-managed entrance link interface.")


class _CpfrMCExitLinksMaxUtil_Type(Unsigned32):
    """Custom type cpfrMCExitLinksMaxUtil based on Unsigned32"""
    defaultValue = 20

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CpfrMCExitLinksMaxUtil_Type.__name__ = "Unsigned32"
_CpfrMCExitLinksMaxUtil_Object = MibTableColumn
cpfrMCExitLinksMaxUtil = _CpfrMCExitLinksMaxUtil_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 1, 1, 9),
    _CpfrMCExitLinksMaxUtil_Type()
)
cpfrMCExitLinksMaxUtil.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMCExitLinksMaxUtil.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMCExitLinksMaxUtil.setUnits("percent")
if mibBuilder.loadTexts:
    cpfrMCExitLinksMaxUtil.setDescription("This object specifies the maximum utilization of outbound traffic that can be transmitted over a PfR-managed exit interface.")


class _CpfrMCPortNumber_Type(InetPortNumber):
    """Custom type cpfrMCPortNumber based on InetPortNumber"""
    defaultValue = 3949


_CpfrMCPortNumber_Type.__name__ = "InetPortNumber"
_CpfrMCPortNumber_Object = MibTableColumn
cpfrMCPortNumber = _CpfrMCPortNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 1, 1, 10),
    _CpfrMCPortNumber_Type()
)
cpfrMCPortNumber.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMCPortNumber.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMCPortNumber.setDescription("This object specifies a dynamic port number for communication between a PfR MC and a PfR BR.")


class _CpfrMCTracerouteProbeDelay_Type(Unsigned32):
    """Custom type cpfrMCTracerouteProbeDelay based on Unsigned32"""
    defaultValue = 10000

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrMCTracerouteProbeDelay_Type.__name__ = "Unsigned32"
_CpfrMCTracerouteProbeDelay_Object = MibTableColumn
cpfrMCTracerouteProbeDelay = _CpfrMCTracerouteProbeDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 1, 1, 11),
    _CpfrMCTracerouteProbeDelay_Type()
)
cpfrMCTracerouteProbeDelay.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMCTracerouteProbeDelay.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMCTracerouteProbeDelay.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cpfrMCTracerouteProbeDelay.setDescription("This object specifies the time interval between traceroute probe cycles.")


class _CpfrMCRsvpPostDialDelay_Type(Unsigned32):
    """Custom type cpfrMCRsvpPostDialDelay based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrMCRsvpPostDialDelay_Type.__name__ = "Unsigned32"
_CpfrMCRsvpPostDialDelay_Object = MibTableColumn
cpfrMCRsvpPostDialDelay = _CpfrMCRsvpPostDialDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 1, 1, 12),
    _CpfrMCRsvpPostDialDelay_Type()
)
cpfrMCRsvpPostDialDelay.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMCRsvpPostDialDelay.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMCRsvpPostDialDelay.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cpfrMCRsvpPostDialDelay.setDescription("This object specifies the delay before PfR returns the default routing path to RSVP.")


class _CpfrMCRsvpSignalingRetries_Type(Unsigned32):
    """Custom type cpfrMCRsvpSignalingRetries based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrMCRsvpSignalingRetries_Type.__name__ = "Unsigned32"
_CpfrMCRsvpSignalingRetries_Object = MibTableColumn
cpfrMCRsvpSignalingRetries = _CpfrMCRsvpSignalingRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 1, 1, 13),
    _CpfrMCRsvpSignalingRetries_Type()
)
cpfrMCRsvpSignalingRetries.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMCRsvpSignalingRetries.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMCRsvpSignalingRetries.setUnits("retries")
if mibBuilder.loadTexts:
    cpfrMCRsvpSignalingRetries.setDescription("This object specifies the number of retries that RSVP will query PfR for the alternate path.")


class _CpfrMCNetflowExporter_Type(SnmpAdminString):
    """Custom type cpfrMCNetflowExporter based on SnmpAdminString"""
    defaultValue = OctetString("")


_CpfrMCNetflowExporter_Type.__name__ = "SnmpAdminString"
_CpfrMCNetflowExporter_Object = MibTableColumn
cpfrMCNetflowExporter = _CpfrMCNetflowExporter_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 1, 1, 14),
    _CpfrMCNetflowExporter_Type()
)
cpfrMCNetflowExporter.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMCNetflowExporter.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMCNetflowExporter.setDescription("This object specifies the name of PfR Netflow exporter.")


class _CpfrMCAdminStatus_Type(Integer32):
    """Custom type cpfrMCAdminStatus based on Integer32"""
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


_CpfrMCAdminStatus_Type.__name__ = "Integer32"
_CpfrMCAdminStatus_Object = MibTableColumn
cpfrMCAdminStatus = _CpfrMCAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 1, 1, 15),
    _CpfrMCAdminStatus_Type()
)
cpfrMCAdminStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMCAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMCAdminStatus.setDescription("This object can be used to enable or disable PfR operation in the system. 'enable' Enable MC on the router. 'disable' Disable MC on the router.")


class _CpfrMCOperStatus_Type(Integer32):
    """Custom type cpfrMCOperStatus based on Integer32"""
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


_CpfrMCOperStatus_Type.__name__ = "Integer32"
_CpfrMCOperStatus_Object = MibTableColumn
cpfrMCOperStatus = _CpfrMCOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 1, 1, 16),
    _CpfrMCOperStatus_Type()
)
cpfrMCOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrMCOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMCOperStatus.setDescription("This object indicates the operational status of PfR MC. 'active' MC is active. 'inactive' MC is not active.")


class _CpfrMCConnStatus_Type(Integer32):
    """Custom type cpfrMCConnStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("success", 1),
          ("closed", 2))
    )


_CpfrMCConnStatus_Type.__name__ = "Integer32"
_CpfrMCConnStatus_Object = MibTableColumn
cpfrMCConnStatus = _CpfrMCConnStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 1, 1, 17),
    _CpfrMCConnStatus_Type()
)
cpfrMCConnStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrMCConnStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMCConnStatus.setDescription("This object indicates the state of the connection between MC and BRs. 'success' MC is successfully connected to at least one BR. 'closed' MC is not connected to any BR.")


class _CpfrMCNumofBorderRouters_Type(Gauge32):
    """Custom type cpfrMCNumofBorderRouters based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrMCNumofBorderRouters_Type.__name__ = "Gauge32"
_CpfrMCNumofBorderRouters_Object = MibTableColumn
cpfrMCNumofBorderRouters = _CpfrMCNumofBorderRouters_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 1, 1, 18),
    _CpfrMCNumofBorderRouters_Type()
)
cpfrMCNumofBorderRouters.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrMCNumofBorderRouters.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMCNumofBorderRouters.setUnits("border routers")
if mibBuilder.loadTexts:
    cpfrMCNumofBorderRouters.setDescription("This object indicates the number of BRs that peer with the MC.")


class _CpfrMCNumofExits_Type(Gauge32):
    """Custom type cpfrMCNumofExits based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrMCNumofExits_Type.__name__ = "Gauge32"
_CpfrMCNumofExits_Object = MibTableColumn
cpfrMCNumofExits = _CpfrMCNumofExits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 1, 1, 19),
    _CpfrMCNumofExits_Type()
)
cpfrMCNumofExits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrMCNumofExits.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMCNumofExits.setUnits("exits")
if mibBuilder.loadTexts:
    cpfrMCNumofExits.setDescription("This object indicates the total number of PfR external interfaces configured on a MC.")


class _CpfrMCLearnState_Type(Integer32):
    """Custom type cpfrMCLearnState based on Integer32"""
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
        *(("disabled", 1),
          ("started", 2),
          ("writing", 3),
          ("sleep", 4),
          ("retry", 5))
    )


_CpfrMCLearnState_Type.__name__ = "Integer32"
_CpfrMCLearnState_Object = MibTableColumn
cpfrMCLearnState = _CpfrMCLearnState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 1, 1, 20),
    _CpfrMCLearnState_Type()
)
cpfrMCLearnState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrMCLearnState.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMCLearnState.setDescription("This object indicates the status of PfR learning operation. 'disable' PfR learning mode is not enabled. 'started' PfR is learning TCs. 'writing' PfR is storing the learned data of TCs. 'sleep' PfR is waiting for entering into another learning period. 'retry' PfR is retrying to learn the TCs.")
_CpfrMCLearnStateTimeRemain_Type = Unsigned32
_CpfrMCLearnStateTimeRemain_Object = MibTableColumn
cpfrMCLearnStateTimeRemain = _CpfrMCLearnStateTimeRemain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 1, 1, 21),
    _CpfrMCLearnStateTimeRemain_Type()
)
cpfrMCLearnStateTimeRemain.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrMCLearnStateTimeRemain.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMCLearnStateTimeRemain.setUnits("seconds")
if mibBuilder.loadTexts:
    cpfrMCLearnStateTimeRemain.setDescription("This object indicates time remaining in the current prefix learning period measured in seconds.")
_CpfrMCPrefixCount_Type = Counter32
_CpfrMCPrefixCount_Object = MibTableColumn
cpfrMCPrefixCount = _CpfrMCPrefixCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 1, 1, 22),
    _CpfrMCPrefixCount_Type()
)
cpfrMCPrefixCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrMCPrefixCount.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMCPrefixCount.setUnits("prefixes")
if mibBuilder.loadTexts:
    cpfrMCPrefixCount.setDescription("This object indicates the total number of prefixes PfR is monitoring.")
_CpfrMCPrefixLearned_Type = Counter32
_CpfrMCPrefixLearned_Object = MibTableColumn
cpfrMCPrefixLearned = _CpfrMCPrefixLearned_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 1, 1, 23),
    _CpfrMCPrefixLearned_Type()
)
cpfrMCPrefixLearned.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrMCPrefixLearned.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMCPrefixLearned.setUnits("prefixes")
if mibBuilder.loadTexts:
    cpfrMCPrefixLearned.setDescription("This object indicates the number of prefixes PfR has learned.")
_CpfrMCPrefixConfigured_Type = Counter32
_CpfrMCPrefixConfigured_Object = MibTableColumn
cpfrMCPrefixConfigured = _CpfrMCPrefixConfigured_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 1, 1, 24),
    _CpfrMCPrefixConfigured_Type()
)
cpfrMCPrefixConfigured.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrMCPrefixConfigured.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMCPrefixConfigured.setDescription("This object indicates the number of configured prefixes PfR is monitoring.")
_CpfrMCPbrMet_Type = TruthValue
_CpfrMCPbrMet_Object = MibTableColumn
cpfrMCPbrMet = _CpfrMCPbrMet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 1, 1, 25),
    _CpfrMCPbrMet_Type()
)
cpfrMCPbrMet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrMCPbrMet.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMCPbrMet.setDescription("This object indicates whether the PBR requirements have been met. If PBR requirements are not met, the BRs cannot communicate with each other over the internal interfaces and cannot redirect traffic to each other using PBR route maps.")


class _CpfrMCLoggingAdminStatus_Type(Integer32):
    """Custom type cpfrMCLoggingAdminStatus based on Integer32"""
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


_CpfrMCLoggingAdminStatus_Type.__name__ = "Integer32"
_CpfrMCLoggingAdminStatus_Object = MibTableColumn
cpfrMCLoggingAdminStatus = _CpfrMCLoggingAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 1, 1, 26),
    _CpfrMCLoggingAdminStatus_Type()
)
cpfrMCLoggingAdminStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMCLoggingAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMCLoggingAdminStatus.setDescription("This object specifies whether logging is enabled or not on PfR MC. 'enable' logging is enabled. 'disable' logging is disabled.")


class _CpfrMCControlMode_Type(Integer32):
    """Custom type cpfrMCControlMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("observe", 1),
          ("control", 2))
    )


_CpfrMCControlMode_Type.__name__ = "Integer32"
_CpfrMCControlMode_Object = MibTableColumn
cpfrMCControlMode = _CpfrMCControlMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 1, 1, 27),
    _CpfrMCControlMode_Type()
)
cpfrMCControlMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMCControlMode.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMCControlMode.setDescription("This object specifies PfR MC control-mode. 'observe' PfR doesn't control traffic classes, but observes them. 'control' PfR controls traffic classes.")


class _CpfrMCClear_Type(Integer32):
    """Custom type cpfrMCClear based on Integer32"""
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
        *(("none", 1),
          ("clearAll", 2),
          ("clearAllPrefixes", 3),
          ("clearAllBorders", 4))
    )


_CpfrMCClear_Type.__name__ = "Integer32"
_CpfrMCClear_Object = MibTableColumn
cpfrMCClear = _CpfrMCClear_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 1, 1, 28),
    _CpfrMCClear_Type()
)
cpfrMCClear.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMCClear.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMCClear.setDescription("This object specifies the clear operation that an MC should perform. A read on this object will return the last successful clear operation performed by the master controller. 'none' No clear operation was executed by MC since the time it became operational. This is read-only. 'clearAll' Specifies the MC to clear all prefixes in PfR master database, connections to all border routers, and restart the PfR master process. 'clearAllPrefixes' Specifies the MC to clear all prefixes in PfR master database. 'clearAllBorders' Specifies the MC to clear connections to all border routers.")
_CpfrMCLastClearTime_Type = TimeStamp
_CpfrMCLastClearTime_Object = MibTableColumn
cpfrMCLastClearTime = _CpfrMCLastClearTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 1, 1, 29),
    _CpfrMCLastClearTime_Type()
)
cpfrMCLastClearTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrMCLastClearTime.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMCLastClearTime.setDescription("This object indicates the value of sysUpTime the last time the MC successfully performed a clear operation.")


class _CpfrMCNotifisControl_Type(Integer32):
    """Custom type cpfrMCNotifisControl based on Integer32"""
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


_CpfrMCNotifisControl_Type.__name__ = "Integer32"
_CpfrMCNotifisControl_Object = MibTableColumn
cpfrMCNotifisControl = _CpfrMCNotifisControl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 1, 1, 30),
    _CpfrMCNotifisControl_Type()
)
cpfrMCNotifisControl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMCNotifisControl.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMCNotifisControl.setDescription("This object specifies whether PfR notifications is enabled or not from PfR MC. 'enable' notification is enabled. 'disable' notification is disabled.")


class _CpfrMCChangeConfigType_Type(Integer32):
    """Custom type cpfrMCChangeConfigType based on Integer32"""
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
        *(("cpfrMCLoggingAdminStatus", 1),
          ("cpfrMCAdminStatus", 2),
          ("cpfrMCControlMode", 3),
          ("cpfrMCClear", 4))
    )


_CpfrMCChangeConfigType_Type.__name__ = "Integer32"
_CpfrMCChangeConfigType_Object = MibTableColumn
cpfrMCChangeConfigType = _CpfrMCChangeConfigType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 1, 1, 31),
    _CpfrMCChangeConfigType_Type()
)
cpfrMCChangeConfigType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cpfrMCChangeConfigType.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMCChangeConfigType.setDescription("This object indicates which of the following configuration is changed. 'cpfrMCLoggingAdminStatus' cpfrMCLoggingAdminStatus is changed. 'cpfrMCAdminStatus' cpfrMCAdminStatus is changed. 'cpfrMCControlMode' cpfrMCControlMode is changed. 'cpfrMCClear' cpfrMCClear is changed.")
_CpfrMCChangeConfigValue_Type = Integer32
_CpfrMCChangeConfigValue_Object = MibTableColumn
cpfrMCChangeConfigValue = _CpfrMCChangeConfigValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 1, 1, 32),
    _CpfrMCChangeConfigValue_Type()
)
cpfrMCChangeConfigValue.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cpfrMCChangeConfigValue.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMCChangeConfigValue.setDescription("This object indicates the value to which the type of configuration specified in cpfrMCChangeConfigType, is changed.")
_CpfrMapTable_Object = MibTable
cpfrMapTable = _CpfrMapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2)
)
if mibBuilder.loadTexts:
    cpfrMapTable.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapTable.setDescription("This table lists the PfR map instances created by the system. This table has a sparse expansion dependent relationship on cpfrMCTable, containing one or more rows for each cpfrMCEntry.")
_CpfrMapEntry_Object = MibTableRow
cpfrMapEntry = _CpfrMapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1)
)
cpfrMapEntry.setIndexNames(
    (0, "CISCO-PFR-MIB", "cpfrMapIndex"),
    (0, "CISCO-PFR-MIB", "cpfrMapPolicyIndex"),
)
if mibBuilder.loadTexts:
    cpfrMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapEntry.setDescription("An entry describing the configuration of one PfR map. A device creates a row in a cpfrMapTable when it specifies a PfR map. Likewise, such a device destroys a row in the cpfrBRTable when removing a PfR map. A peer SNMP entity may create a PfR map by setting an instance of cpfrMapRowStatus to 'createAndWait' or 'createAndGo'. Observe that an implementation that does not support these option must specify these limitations in an agent capability statement. Other management entities (e.g., the local console) may create a PfR Map. In these cases, the system must automatically create a row in the cpfrMapTable. A peer SNMP entity may destroy a PfR map by setting the corresponding instance of cpfrMapRowStatus to 'destroy'. Observe that an implementation that does not support this option must specify this limitation in an agent capability statement. Other management entities may destroy a Map. In these cases, the system must automatically destroy the corresponding row in the cpfrMapTable. The system automatically destroys rows when the system or EMS/NMS destroys the corresponding entry in cpfrMCEntry.")
_CpfrMapIndex_Type = PfrMapIndex
_CpfrMapIndex_Object = MibTableColumn
cpfrMapIndex = _CpfrMapIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 1),
    _CpfrMapIndex_Type()
)
cpfrMapIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpfrMapIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapIndex.setDescription("This object indicates an arbitrary integer-value that uniquely identifies a set of PfR policy maps.")
_CpfrMapPolicyIndex_Type = PfrMapPolicyIndex
_CpfrMapPolicyIndex_Object = MibTableColumn
cpfrMapPolicyIndex = _CpfrMapPolicyIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 2),
    _CpfrMapPolicyIndex_Type()
)
cpfrMapPolicyIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpfrMapPolicyIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapPolicyIndex.setDescription("This object indicates an arbitrary integer-value that, in combination with cpfrMapIndex, uniquely identifies a PfR policy map.")


class _CpfrMapStorageType_Type(StorageType):
    """Custom type cpfrMapStorageType based on StorageType"""
    defaultValue = 3


_CpfrMapStorageType_Type.__name__ = "StorageType"
_CpfrMapStorageType_Object = MibTableColumn
cpfrMapStorageType = _CpfrMapStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 3),
    _CpfrMapStorageType_Type()
)
cpfrMapStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapStorageType.setDescription("This object specifies the memory realization of the row. The following columnar objects are allowed to be writable when the storageType of this entry is permanent(4): cpfrMapIndex, cpfrMapPolicyIndex, cpfrMapStorageType, cpfrMapRowStatus, cpfrMapName, cpfrMapBackoffMinTimer, cpfrMapBackoffMaxTimer, cpfrMapBackoffStepTimer, cpfrMapDelayType, cpfrMapDelayRelativePercent, cpfrMapDelayThresholdMax, cpfrMapHolddownTimer, cpfrMapPrefixForwardInterface, cpfrMapJitterThresholdMax, cpfrMapLinkGroupName, cpfrMapFallbackLinkGroupName, cpfrMapLossType, cpfrMapLossRelativeAvg, cpfrMapLossThresholdMax, cpfrMapModeMonitor, cpfrMapModeRouteOpts,cpfrMapRouteMetricBgpLocalPref, cpfrMapRouteMetricEigrpTagCommunity, cpfrMapRouteMetricStaticTag, cpfrMapModeSelectExitType, cpfrMapMossThresholdMin, cpfrMapMossPercentage, cpfrMapNextHopAddressType, cpfrMapNextHopAddress, cpfrMapPeriodicTimer, cpfrMapActiveProbeFrequency, cpfrMapActiveProbePackets, cpfrMapTracerouteReporting, cpfrMapUnreachableType, cpfrMapUnreachableRelativeAvg, cpfrMapUnreachableThresholdMax, cpfrMapRoundRobinResolver.")
_CpfrMapRowStatus_Type = RowStatus
_CpfrMapRowStatus_Object = MibTableColumn
cpfrMapRowStatus = _CpfrMapRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 4),
    _CpfrMapRowStatus_Type()
)
cpfrMapRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapRowStatus.setDescription("This object specifies the status of a row in the PfR map table. The following columnar objects must be valid in order to transition the row to the active state: cpfrMapName. The following columnar objects can be modified when the row is in the active state: None")
_CpfrMapName_Type = SnmpAdminString
_CpfrMapName_Object = MibTableColumn
cpfrMapName = _CpfrMapName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 5),
    _CpfrMapName_Type()
)
cpfrMapName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapName.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapName.setDescription("This object specifies the name of a PfR map.")


class _CpfrMapBackoffMinTimer_Type(Unsigned32):
    """Custom type cpfrMapBackoffMinTimer based on Unsigned32"""
    defaultValue = 300

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrMapBackoffMinTimer_Type.__name__ = "Unsigned32"
_CpfrMapBackoffMinTimer_Object = MibTableColumn
cpfrMapBackoffMinTimer = _CpfrMapBackoffMinTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 6),
    _CpfrMapBackoffMinTimer_Type()
)
cpfrMapBackoffMinTimer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapBackoffMinTimer.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapBackoffMinTimer.setUnits("seconds")
if mibBuilder.loadTexts:
    cpfrMapBackoffMinTimer.setDescription("This object specifies the minimum value for the backoff timer. The backoff timer is used to configure a PfR map to set the transition period for which the MC holds an out-of-policy prefix.")


class _CpfrMapBackoffMaxTimer_Type(Unsigned32):
    """Custom type cpfrMapBackoffMaxTimer based on Unsigned32"""
    defaultValue = 3000

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrMapBackoffMaxTimer_Type.__name__ = "Unsigned32"
_CpfrMapBackoffMaxTimer_Object = MibTableColumn
cpfrMapBackoffMaxTimer = _CpfrMapBackoffMaxTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 7),
    _CpfrMapBackoffMaxTimer_Type()
)
cpfrMapBackoffMaxTimer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapBackoffMaxTimer.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapBackoffMaxTimer.setUnits("seconds")
if mibBuilder.loadTexts:
    cpfrMapBackoffMaxTimer.setDescription("This object specifies the maximum value for the backoff timer. If the maximum timer expires and all PfR-managed exits are out-of-policy, PfR will install the best available exit and reset the minimum timer.")


class _CpfrMapBackoffStepTimer_Type(Unsigned32):
    """Custom type cpfrMapBackoffStepTimer based on Unsigned32"""
    defaultValue = 300

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrMapBackoffStepTimer_Type.__name__ = "Unsigned32"
_CpfrMapBackoffStepTimer_Object = MibTableColumn
cpfrMapBackoffStepTimer = _CpfrMapBackoffStepTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 8),
    _CpfrMapBackoffStepTimer_Type()
)
cpfrMapBackoffStepTimer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapBackoffStepTimer.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapBackoffStepTimer.setUnits("seconds")
if mibBuilder.loadTexts:
    cpfrMapBackoffStepTimer.setDescription("This object specifies the time period value for the step timer. PfR users the step timer to add time to the out-of-policy waiting period each time the backoff timer expires and PfR is unable to find an in-policy exit. The backoff timer is initialized to the minimum timer and incremented by the step timer until it reaches the maximum timer.")
_CpfrMapDelayType_Type = PfrMetricPolicyType
_CpfrMapDelayType_Object = MibTableColumn
cpfrMapDelayType = _CpfrMapDelayType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 9),
    _CpfrMapDelayType_Type()
)
cpfrMapDelayType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapDelayType.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapDelayType.setDescription("This object specifies the delay type of a PfR map. It is used to set the delay threshold as a relative percentage or as an absolute value for match criteria.")


class _CpfrMapDelayRelativePercent_Type(Unsigned32):
    """Custom type cpfrMapDelayRelativePercent based on Unsigned32"""
    defaultValue = 500

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_CpfrMapDelayRelativePercent_Type.__name__ = "Unsigned32"
_CpfrMapDelayRelativePercent_Object = MibTableColumn
cpfrMapDelayRelativePercent = _CpfrMapDelayRelativePercent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 10),
    _CpfrMapDelayRelativePercent_Type()
)
cpfrMapDelayRelativePercent.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapDelayRelativePercent.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapDelayRelativePercent.setUnits("tenths of percent")
if mibBuilder.loadTexts:
    cpfrMapDelayRelativePercent.setDescription("This object specifies a relative delay threshold based on a comparison of short-term and long-term delay percentages. The value of this object is valid if the corresponding value of cpfrMapDelayType is set to 'relative'.")


class _CpfrMapDelayThresholdMax_Type(Unsigned32):
    """Custom type cpfrMapDelayThresholdMax based on Unsigned32"""
    defaultValue = 5000

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrMapDelayThresholdMax_Type.__name__ = "Unsigned32"
_CpfrMapDelayThresholdMax_Object = MibTableColumn
cpfrMapDelayThresholdMax = _CpfrMapDelayThresholdMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 11),
    _CpfrMapDelayThresholdMax_Type()
)
cpfrMapDelayThresholdMax.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapDelayThresholdMax.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapDelayThresholdMax.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cpfrMapDelayThresholdMax.setDescription("This object specifies the absolute maximum delay time. The value of this object is valid if the corresponding value of cpfrMapDelayType is set to 'threshold'.")


class _CpfrMapHolddownTimer_Type(Unsigned32):
    """Custom type cpfrMapHolddownTimer based on Unsigned32"""
    defaultValue = 300

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrMapHolddownTimer_Type.__name__ = "Unsigned32"
_CpfrMapHolddownTimer_Object = MibTableColumn
cpfrMapHolddownTimer = _CpfrMapHolddownTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 12),
    _CpfrMapHolddownTimer_Type()
)
cpfrMapHolddownTimer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapHolddownTimer.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapHolddownTimer.setUnits("seconds")
if mibBuilder.loadTexts:
    cpfrMapHolddownTimer.setDescription("This object specifies the route dampening time period. It is used to configure the prefix route dampening timer for the minimum period of time in which a new exit must be used before an alternate exit can be selected.")


class _CpfrMapPrefixForwardInterface_Type(InterfaceIndexOrZero):
    """Custom type cpfrMapPrefixForwardInterface based on InterfaceIndexOrZero"""
    defaultValue = 0


_CpfrMapPrefixForwardInterface_Type.__name__ = "InterfaceIndexOrZero"
_CpfrMapPrefixForwardInterface_Object = MibTableColumn
cpfrMapPrefixForwardInterface = _CpfrMapPrefixForwardInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 13),
    _CpfrMapPrefixForwardInterface_Type()
)
cpfrMapPrefixForwardInterface.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapPrefixForwardInterface.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapPrefixForwardInterface.setDescription("This object specifies whether or not a null forwarding interface has been configured. This interface is always up and can never forward or receive traffic; encapsulation always fails. Null interfaces are used as a low-overhead method of discarding unnecessary network traffic.")


class _CpfrMapJitterThresholdMax_Type(Unsigned32):
    """Custom type cpfrMapJitterThresholdMax based on Unsigned32"""
    defaultValue = 30

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrMapJitterThresholdMax_Type.__name__ = "Unsigned32"
_CpfrMapJitterThresholdMax_Object = MibTableColumn
cpfrMapJitterThresholdMax = _CpfrMapJitterThresholdMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 14),
    _CpfrMapJitterThresholdMax_Type()
)
cpfrMapJitterThresholdMax.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapJitterThresholdMax.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapJitterThresholdMax.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cpfrMapJitterThresholdMax.setDescription("This object specifies the maximum tolerable jitter value permitted on an exit link.")


class _CpfrMapLinkGroupName_Type(SnmpAdminString):
    """Custom type cpfrMapLinkGroupName based on SnmpAdminString"""
    defaultValue = OctetString("")


_CpfrMapLinkGroupName_Type.__name__ = "SnmpAdminString"
_CpfrMapLinkGroupName_Object = MibTableColumn
cpfrMapLinkGroupName = _CpfrMapLinkGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 15),
    _CpfrMapLinkGroupName_Type()
)
cpfrMapLinkGroupName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapLinkGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapLinkGroupName.setDescription("This object specifies the primary link group to be used by PfR to select an exit. It allows a group of exit links to be defined as a preferred set of links for PfR to use when optimizing TCs specified in a PfR policy.")


class _CpfrMapFallbackLinkGroupName_Type(SnmpAdminString):
    """Custom type cpfrMapFallbackLinkGroupName based on SnmpAdminString"""
    defaultValue = OctetString("")


_CpfrMapFallbackLinkGroupName_Type.__name__ = "SnmpAdminString"
_CpfrMapFallbackLinkGroupName_Object = MibTableColumn
cpfrMapFallbackLinkGroupName = _CpfrMapFallbackLinkGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 16),
    _CpfrMapFallbackLinkGroupName_Type()
)
cpfrMapFallbackLinkGroupName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapFallbackLinkGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapFallbackLinkGroupName.setDescription("This object specifies a fallback link group to be used if all the exits in the primary link group are out-of-policy (OOP).")
_CpfrMapLossType_Type = PfrMetricPolicyType
_CpfrMapLossType_Object = MibTableColumn
cpfrMapLossType = _CpfrMapLossType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 17),
    _CpfrMapLossType_Type()
)
cpfrMapLossType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapLossType.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapLossType.setDescription("This object specifies the loss type configuration used by PfR. It specifies the relative percentage or maximum number of packets that PfR will permit to be lost during transmission on an exit link.")


class _CpfrMapLossRelativeAvg_Type(Unsigned32):
    """Custom type cpfrMapLossRelativeAvg based on Unsigned32"""
    defaultValue = 100

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrMapLossRelativeAvg_Type.__name__ = "Unsigned32"
_CpfrMapLossRelativeAvg_Object = MibTableColumn
cpfrMapLossRelativeAvg = _CpfrMapLossRelativeAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 18),
    _CpfrMapLossRelativeAvg_Type()
)
cpfrMapLossRelativeAvg.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapLossRelativeAvg.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapLossRelativeAvg.setUnits("tenths of percent")
if mibBuilder.loadTexts:
    cpfrMapLossRelativeAvg.setDescription("This object specifies a relative percentage of packet loss based on a comparison of short-term and long-term packet loss percentages. The value of this object is valid if the corresponding value of cpfrMapLossType is set to 'relative'.")


class _CpfrMapLossThresholdMax_Type(Unsigned32):
    """Custom type cpfrMapLossThresholdMax based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrMapLossThresholdMax_Type.__name__ = "Unsigned32"
_CpfrMapLossThresholdMax_Object = MibTableColumn
cpfrMapLossThresholdMax = _CpfrMapLossThresholdMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 19),
    _CpfrMapLossThresholdMax_Type()
)
cpfrMapLossThresholdMax.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapLossThresholdMax.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapLossThresholdMax.setUnits("packets-per-million")
if mibBuilder.loadTexts:
    cpfrMapLossThresholdMax.setDescription("This object specifies absolute packet loss based on packets per million (PPM). The value of this object is valid if the corresponding value of cpfrMapLossType is set to 'threshold'.")


class _CpfrMapModeMonitor_Type(Integer32):
    """Custom type cpfrMapModeMonitor based on Integer32"""
    defaultValue = 3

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
        *(("active", 1),
          ("activeThroughput", 2),
          ("both", 3),
          ("fast", 4),
          ("passive", 5))
    )


_CpfrMapModeMonitor_Type.__name__ = "Integer32"
_CpfrMapModeMonitor_Object = MibTableColumn
cpfrMapModeMonitor = _CpfrMapModeMonitor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 20),
    _CpfrMapModeMonitor_Type()
)
cpfrMapModeMonitor.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapModeMonitor.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapModeMonitor.setDescription("This object specifies how a PfR MC using this PfR map should monitor the TCs. 'active' Enable active monitoring. 'activethrougput' Enable active monitoring with throughput data from passive monitoring. 'both' Enable both active and passive monitoring. 'fast' Enable continuous active and passive monitoring. 'passive' Enable passive monitoring.")


class _CpfrMapModeRouteOpts_Type(Integer32):
    """Custom type cpfrMapModeRouteOpts based on Integer32"""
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
        *(("control", 1),
          ("observe", 2),
          ("metric", 3))
    )


_CpfrMapModeRouteOpts_Type.__name__ = "Integer32"
_CpfrMapModeRouteOpts_Object = MibTableColumn
cpfrMapModeRouteOpts = _CpfrMapModeRouteOpts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 21),
    _CpfrMapModeRouteOpts_Type()
)
cpfrMapModeRouteOpts.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapModeRouteOpts.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapModeRouteOpts.setDescription("This object specifies how a PfR MC using this PfR map should control the TCs. 'control' Monitor and report performance data and use the data to make route changes that will optimize performance. 'observe' Monitor and report performance data without making any route changes. 'metric' Enable route control based on BGP Local preference, EIGRP community tag, or a specific static route tag.")


class _CpfrMapRouteMetricBgpLocalPref_Type(Unsigned32):
    """Custom type cpfrMapRouteMetricBgpLocalPref based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrMapRouteMetricBgpLocalPref_Type.__name__ = "Unsigned32"
_CpfrMapRouteMetricBgpLocalPref_Object = MibTableColumn
cpfrMapRouteMetricBgpLocalPref = _CpfrMapRouteMetricBgpLocalPref_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 22),
    _CpfrMapRouteMetricBgpLocalPref_Type()
)
cpfrMapRouteMetricBgpLocalPref.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapRouteMetricBgpLocalPref.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapRouteMetricBgpLocalPref.setDescription("This object specifies the BGP local preference for PfR controlled routes. The value of this object is valid if the corresponding value of cpfrMapModeRouteOpts is set to 'metric'. The value 0 is not a valid BGP local preference. Configuring 0 disables route control based on BGP local preference.")


class _CpfrMapRouteMetricEigrpTagCommunity_Type(Unsigned32):
    """Custom type cpfrMapRouteMetricEigrpTagCommunity based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrMapRouteMetricEigrpTagCommunity_Type.__name__ = "Unsigned32"
_CpfrMapRouteMetricEigrpTagCommunity_Object = MibTableColumn
cpfrMapRouteMetricEigrpTagCommunity = _CpfrMapRouteMetricEigrpTagCommunity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 23),
    _CpfrMapRouteMetricEigrpTagCommunity_Type()
)
cpfrMapRouteMetricEigrpTagCommunity.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapRouteMetricEigrpTagCommunity.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapRouteMetricEigrpTagCommunity.setDescription("This object specifies the community value to an EIGRP route under PfR control. The value of this object is valid if the corresponding value of cpfrMapModeRouteOpts is set to 'metric'. The value 0 is not a valid EIGRP Community tag. Configuring 0 disables route control based on EIGRP.")


class _CpfrMapRouteMetricStaticTag_Type(Unsigned32):
    """Custom type cpfrMapRouteMetricStaticTag based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrMapRouteMetricStaticTag_Type.__name__ = "Unsigned32"
_CpfrMapRouteMetricStaticTag_Object = MibTableColumn
cpfrMapRouteMetricStaticTag = _CpfrMapRouteMetricStaticTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 24),
    _CpfrMapRouteMetricStaticTag_Type()
)
cpfrMapRouteMetricStaticTag.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapRouteMetricStaticTag.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapRouteMetricStaticTag.setDescription("This object specifies the tag to a static route under PfR control. The value of this object is valid if the corresponding value of cpfrMapModeRouteOpts is set to 'metric'. The value 0 is not a valid Static tag. Configuring 0 disables route control based on static tag.")


class _CpfrMapModeSelectExitType_Type(Integer32):
    """Custom type cpfrMapModeSelectExitType based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("best", 1),
          ("good", 2))
    )


_CpfrMapModeSelectExitType_Type.__name__ = "Integer32"
_CpfrMapModeSelectExitType_Object = MibTableColumn
cpfrMapModeSelectExitType = _CpfrMapModeSelectExitType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 25),
    _CpfrMapModeSelectExitType_Type()
)
cpfrMapModeSelectExitType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapModeSelectExitType.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapModeSelectExitType.setDescription("This object specifies how a PfR MC using this PfR map should select an exit based on performance or policy. 'best' Select the best exit based on performance or policy. 'good' Select the first exit that is in policy.")


class _CpfrMapMOSThresholdMin_Type(Unsigned32):
    """Custom type cpfrMapMOSThresholdMin based on Unsigned32"""
    defaultValue = 360

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrMapMOSThresholdMin_Type.__name__ = "Unsigned32"
_CpfrMapMOSThresholdMin_Object = MibTableColumn
cpfrMapMOSThresholdMin = _CpfrMapMOSThresholdMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 26),
    _CpfrMapMOSThresholdMin_Type()
)
cpfrMapMOSThresholdMin.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapMOSThresholdMin.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapMOSThresholdMin.setDescription("This object specifies a threshold MOS value that represents a minimum voice quality for exit link utilization.")


class _CpfrMapMOSPercentage_Type(Unsigned32):
    """Custom type cpfrMapMOSPercentage based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrMapMOSPercentage_Type.__name__ = "Unsigned32"
_CpfrMapMOSPercentage_Object = MibTableColumn
cpfrMapMOSPercentage = _CpfrMapMOSPercentage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 27),
    _CpfrMapMOSPercentage_Type()
)
cpfrMapMOSPercentage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapMOSPercentage.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapMOSPercentage.setUnits("percent")
if mibBuilder.loadTexts:
    cpfrMapMOSPercentage.setDescription("This object specifies a percentage value that is compared with the percentage of MOS samples that are below the MOS threshold. The number of MOS samples over a period of time that are below the threshold MOS value are calculated. If the percentage of MOS samples below the threshold is greater than the configured percentage, PfR determines that the exit link is out-of-policy and searches for an alternate exit link.")
_CpfrMapNextHopAddressType_Type = InetAddressType
_CpfrMapNextHopAddressType_Object = MibTableColumn
cpfrMapNextHopAddressType = _CpfrMapNextHopAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 28),
    _CpfrMapNextHopAddressType_Type()
)
cpfrMapNextHopAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapNextHopAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapNextHopAddressType.setDescription("This object specifies the address type of the address specified as the next hop when PfR is used for sinkhole filtering.")
_CpfrMapNextHopAddress_Type = InetAddress
_CpfrMapNextHopAddress_Object = MibTableColumn
cpfrMapNextHopAddress = _CpfrMapNextHopAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 29),
    _CpfrMapNextHopAddress_Type()
)
cpfrMapNextHopAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapNextHopAddress.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapNextHopAddress.setDescription("This object specifies the next hop address to which PfR forwards packets for matching prefixes. The prefixes that are forwarded to the next hop address are specified by an access list configured in a match clause on the PfR map")


class _CpfrMapPeriodicTimer_Type(Unsigned32):
    """Custom type cpfrMapPeriodicTimer based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrMapPeriodicTimer_Type.__name__ = "Unsigned32"
_CpfrMapPeriodicTimer_Object = MibTableColumn
cpfrMapPeriodicTimer = _CpfrMapPeriodicTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 30),
    _CpfrMapPeriodicTimer_Type()
)
cpfrMapPeriodicTimer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapPeriodicTimer.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapPeriodicTimer.setUnits("seconds")
if mibBuilder.loadTexts:
    cpfrMapPeriodicTimer.setDescription("This object specifies the periodic timer that PfR uses to select the best exit for the matched TCs. When this timer expires, PfR automatically selects the best exit, irrespective of whether the current exit is in-policy or out-of-policy. The periodic timer is reset when the new exit is selected.")


class _CpfrMapActiveProbeFrequency_Type(Unsigned32):
    """Custom type cpfrMapActiveProbeFrequency based on Unsigned32"""
    defaultValue = 60

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrMapActiveProbeFrequency_Type.__name__ = "Unsigned32"
_CpfrMapActiveProbeFrequency_Object = MibTableColumn
cpfrMapActiveProbeFrequency = _CpfrMapActiveProbeFrequency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 31),
    _CpfrMapActiveProbeFrequency_Type()
)
cpfrMapActiveProbeFrequency.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapActiveProbeFrequency.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapActiveProbeFrequency.setUnits("seconds")
if mibBuilder.loadTexts:
    cpfrMapActiveProbeFrequency.setDescription("This object specifies the frequency of active probes configured under a PfR map.")


class _CpfrMapActiveProbePackets_Type(Unsigned32):
    """Custom type cpfrMapActiveProbePackets based on Unsigned32"""
    defaultValue = 100

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrMapActiveProbePackets_Type.__name__ = "Unsigned32"
_CpfrMapActiveProbePackets_Object = MibTableColumn
cpfrMapActiveProbePackets = _CpfrMapActiveProbePackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 32),
    _CpfrMapActiveProbePackets_Type()
)
cpfrMapActiveProbePackets.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapActiveProbePackets.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapActiveProbePackets.setUnits("packets")
if mibBuilder.loadTexts:
    cpfrMapActiveProbePackets.setDescription("This object specifies the number of probe packets generated for each active probe cycle.")


class _CpfrMapTracerouteReporting_Type(Bits):
    """Custom type cpfrMapTracerouteReporting based on Bits"""
    namedValues = NamedValues(
        *(("none", 0),
          ("delay", 1),
          ("loss", 2),
          ("unreachable", 3))
    )

_CpfrMapTracerouteReporting_Type.__name__ = "Bits"
_CpfrMapTracerouteReporting_Object = MibTableColumn
cpfrMapTracerouteReporting = _CpfrMapTracerouteReporting_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 33),
    _CpfrMapTracerouteReporting_Type()
)
cpfrMapTracerouteReporting.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapTracerouteReporting.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapTracerouteReporting.setDescription("This object enables continuous and policy-based traceroute probing. Traceroute probing allows prefix performance to be measured on a hop-by-hop basis. Delay, loss, and reachability measurements are gathered for each hop from the probe source to the target prefix. 'none' Traceroute probing is disabled. 'delay' Delay policy based traceroute probing is enabled. 'loss' Loss policy based traceroute probing is enabled. 'reachability' Reachability policy based traceroute probing is enabled.")


class _CpfrMapUnreachableType_Type(PfrMetricPolicyType):
    """Custom type cpfrMapUnreachableType based on PfrMetricPolicyType"""
    defaultValue = 1


_CpfrMapUnreachableType_Type.__name__ = "PfrMetricPolicyType"
_CpfrMapUnreachableType_Object = MibTableColumn
cpfrMapUnreachableType = _CpfrMapUnreachableType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 34),
    _CpfrMapUnreachableType_Type()
)
cpfrMapUnreachableType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapUnreachableType.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapUnreachableType.setDescription("This object specifies the unreachable type configuration used by PfR. It is used to set the relative percentage or the absolute maximum number of unreachable hosts, based on flows per million (fpm), that PfR will permit from a PfR-managed exit link.")


class _CpfrMapUnreachableRelativeAvg_Type(Unsigned32):
    """Custom type cpfrMapUnreachableRelativeAvg based on Unsigned32"""
    defaultValue = 50


_CpfrMapUnreachableRelativeAvg_Type.__name__ = "Unsigned32"
_CpfrMapUnreachableRelativeAvg_Object = MibTableColumn
cpfrMapUnreachableRelativeAvg = _CpfrMapUnreachableRelativeAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 35),
    _CpfrMapUnreachableRelativeAvg_Type()
)
cpfrMapUnreachableRelativeAvg.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapUnreachableRelativeAvg.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapUnreachableRelativeAvg.setUnits("tenths of percent")
if mibBuilder.loadTexts:
    cpfrMapUnreachableRelativeAvg.setDescription("This object specifies a relative percentage of unreachable hosts. The relative unreachable host percentage is based on a comparison of short-term and long-term measurements. The short-term measurement reflects the percentage of hosts that are unreachable within a 5-minute period. The long-term measurement reflects the percentage of unreachable hosts within a 60-minute period. The following formula is used to calculate this value: Relative percentage of unreachable hosts equals to the difference between short-term percentage and long-term percentage divided by long-term percentage. The master controller measures the difference between these two values as a percentage. If the percentage exceeds the user-defined or default value, the exit link is determined to be out-of-policy. The value of this object is valid if the corresponding value of cpfrMapUnreachableType is set to 'relative'.")


class _CpfrMapUnreachableThresholdMax_Type(Unsigned32):
    """Custom type cpfrMapUnreachableThresholdMax based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrMapUnreachableThresholdMax_Type.__name__ = "Unsigned32"
_CpfrMapUnreachableThresholdMax_Object = MibTableColumn
cpfrMapUnreachableThresholdMax = _CpfrMapUnreachableThresholdMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 36),
    _CpfrMapUnreachableThresholdMax_Type()
)
cpfrMapUnreachableThresholdMax.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapUnreachableThresholdMax.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapUnreachableThresholdMax.setUnits("flows per million")
if mibBuilder.loadTexts:
    cpfrMapUnreachableThresholdMax.setDescription("This object specifies the absolute maximum number of unreachable hosts based on flows per million. The value of this object is valid if the corresponding value of cpfrMapUnreachableType is set to 'threshold'.")


class _CpfrMapRoundRobinResolver_Type(Integer32):
    """Custom type cpfrMapRoundRobinResolver based on Integer32"""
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


_CpfrMapRoundRobinResolver_Type.__name__ = "Integer32"
_CpfrMapRoundRobinResolver_Object = MibTableColumn
cpfrMapRoundRobinResolver = _CpfrMapRoundRobinResolver_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 37),
    _CpfrMapRoundRobinResolver_Type()
)
cpfrMapRoundRobinResolver.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapRoundRobinResolver.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapRoundRobinResolver.setDescription("This object specifies whether the round robin resolver is enabled or disabled. 'enable' Round robin resolver is enabled. 'disable' Round robin resolver is disabled.")


class _CpfrMapEventNotifCtrlType_Type(PfrMetricPolicyType):
    """Custom type cpfrMapEventNotifCtrlType based on PfrMetricPolicyType"""
    defaultValue = 1


_CpfrMapEventNotifCtrlType_Type.__name__ = "PfrMetricPolicyType"
_CpfrMapEventNotifCtrlType_Object = MibTableColumn
cpfrMapEventNotifCtrlType = _CpfrMapEventNotifCtrlType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 38),
    _CpfrMapEventNotifCtrlType_Type()
)
cpfrMapEventNotifCtrlType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapEventNotifCtrlType.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapEventNotifCtrlType.setDescription("This object specifies the event notification control type configuration used by PfR. It is used to set the relative percentage or the absolute threshold value for cpfrMapEventNotifCtrlThreshold object.")
_CpfrMapEventNotifCtrlThreshold_Type = Unsigned32
_CpfrMapEventNotifCtrlThreshold_Object = MibTableColumn
cpfrMapEventNotifCtrlThreshold = _CpfrMapEventNotifCtrlThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 39),
    _CpfrMapEventNotifCtrlThreshold_Type()
)
cpfrMapEventNotifCtrlThreshold.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrMapEventNotifCtrlThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapEventNotifCtrlThreshold.setDescription("This object specifies the absolute event counter threshold or relative percentage threshold used by PfR to throttle the generation of cpfrTCInpolicyThresholdBelowNotify and cpfrTCPrimaryThresholdBelowNotify. If the value is relative percentage threshold, then the notification is generated if cpfrMapEventTCCount over total TC count is more than the value of this percentage. - If the value is absolute event counter threshold, then the notification is generated if cpfrEventTrapTCCount is more than this value.")
_CpfrMapEventTCCount_Type = Unsigned32
_CpfrMapEventTCCount_Object = MibTableColumn
cpfrMapEventTCCount = _CpfrMapEventTCCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 2, 1, 40),
    _CpfrMapEventTCCount_Type()
)
cpfrMapEventTCCount.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMapEventTCCount.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMapEventTCCount.setDescription("This object specifies the current absolute number of traffic classes, whose state are 'default' or 'oopolicy' specified by cpfrTCStatus.")
_CpfrMatchTable_Object = MibTable
cpfrMatchTable = _CpfrMatchTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 3)
)
if mibBuilder.loadTexts:
    cpfrMatchTable.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMatchTable.setDescription("This table lists the match clause instances created by the system. This table has an expansion dependent relationship on cpfrMapTable, containing zero or more rows for each cpfrMapEntry.")
_CpfrMatchEntry_Object = MibTableRow
cpfrMatchEntry = _CpfrMatchEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 3, 1)
)
cpfrMatchEntry.setIndexNames(
    (0, "CISCO-PFR-MIB", "cpfrMapIndex"),
    (0, "CISCO-PFR-MIB", "cpfrMapPolicyIndex"),
)
if mibBuilder.loadTexts:
    cpfrMatchEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMatchEntry.setDescription("An entry describing a match clause PfR uses. A peer SNMP entity may create a match criterion by setting an instance of cpfrMatchStatus to 'createAndWait' or 'createAndGo'. Observe that an implementation that does not support these option must specify these limitations in an agent capability statement. Other management entities (e.g., the local console) may create a match criterion. In these cases, the system must automatically create a row in the cpfrMatchTable. A peer SNMP entity may destroy a match criterion by setting the corresponding instance of cpfrMatchStatus to 'destroy'. Observe that an implementation that does not support this option must specify this limitation in an agent capability statement. Other management entities may destroy a match criterion. In these cases, the system must automatically destroy the corresponding row in the cpfrMatchTable. The system automatically destroys a row when the system or EMS/NMS destroys the corresponding entries in the cpfrMapTable.")


class _CpfrMatchValid_Type(Bits):
    """Custom type cpfrMatchValid based on Bits"""
    namedValues = NamedValues(
        *(("accessList", 0),
          ("prefixList", 1),
          ("learn", 2),
          ("trafficClassACL", 3),
          ("nbarApplicationList", 4),
          ("trafficClassPfx", 5))
    )

_CpfrMatchValid_Type.__name__ = "Bits"
_CpfrMatchValid_Object = MibTableColumn
cpfrMatchValid = _CpfrMatchValid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 3, 1, 1),
    _CpfrMatchValid_Type()
)
cpfrMatchValid.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMatchValid.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMatchValid.setDescription("This object specifies which of those objects are valid. When a user is configuring a match clause, the corresponding bit should also be set to true in this object. The following list shows different types of match clauses, the bit to be set and the corresponding objects. 'access-list' If this bit is set to '1' then corresponding instance of cpfrMatchAccessList is valid. 'prefix-list' If this bit is set to '1' then corresponding instance of cpfrMatchPrefixList is valid. 'inside' If this bit is set to '1' then corresponding instance of cpfrMatchInside is valid. 'learn' If this bit is set to '1' then corresponding instances of cpfrMatchLearnMode and cpfrMatchLearnListName are valid. 'nbarApplicationList' If this bit is set to '1' then corresponding instance of cpfrMatchTCNbarListName is valid.")


class _CpfrMatchAddrAccessList_Type(SnmpAdminString):
    """Custom type cpfrMatchAddrAccessList based on SnmpAdminString"""
    defaultValue = OctetString("")


_CpfrMatchAddrAccessList_Type.__name__ = "SnmpAdminString"
_CpfrMatchAddrAccessList_Object = MibTableColumn
cpfrMatchAddrAccessList = _CpfrMatchAddrAccessList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 3, 1, 2),
    _CpfrMatchAddrAccessList_Type()
)
cpfrMatchAddrAccessList.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMatchAddrAccessList.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMatchAddrAccessList.setDescription("This object specifies the access list used to manually configure a traffic class that matches destination prefixes in an access list used in a PfR map.")


class _CpfrMatchAddrPrefixList_Type(SnmpAdminString):
    """Custom type cpfrMatchAddrPrefixList based on SnmpAdminString"""
    defaultValue = OctetString("")


_CpfrMatchAddrPrefixList_Type.__name__ = "SnmpAdminString"
_CpfrMatchAddrPrefixList_Object = MibTableColumn
cpfrMatchAddrPrefixList = _CpfrMatchAddrPrefixList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 3, 1, 3),
    _CpfrMatchAddrPrefixList_Type()
)
cpfrMatchAddrPrefixList.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMatchAddrPrefixList.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMatchAddrPrefixList.setDescription("This object specifies the prefix list used to manually configure a traffic class that matches destination prefixes in a prefix list.")


class _CpfrMatchAddrPrefixInside_Type(TruthValue):
    """Custom type cpfrMatchAddrPrefixInside based on TruthValue"""
    defaultValue = 2


_CpfrMatchAddrPrefixInside_Type.__name__ = "TruthValue"
_CpfrMatchAddrPrefixInside_Object = MibTableColumn
cpfrMatchAddrPrefixInside = _CpfrMatchAddrPrefixInside_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 3, 1, 4),
    _CpfrMatchAddrPrefixInside_Type()
)
cpfrMatchAddrPrefixInside.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMatchAddrPrefixInside.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMatchAddrPrefixInside.setDescription("This object specifies whether or not the prefixes learned by PfR are within the internal network.")


class _CpfrMatchLearnMode_Type(Integer32):
    """Custom type cpfrMatchLearnMode based on Integer32"""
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
        *(("delay", 1),
          ("inside", 2),
          ("throughput", 3),
          ("list", 4))
    )


_CpfrMatchLearnMode_Type.__name__ = "Integer32"
_CpfrMatchLearnMode_Object = MibTableColumn
cpfrMatchLearnMode = _CpfrMatchLearnMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 3, 1, 5),
    _CpfrMatchLearnMode_Type()
)
cpfrMatchLearnMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMatchLearnMode.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMatchLearnMode.setDescription("This object specifies the mode by which PfR should learn prefixes. 'Delay' PfR learns prefixes based on the highest delay. 'Inside' PfR learns the prefixes inside the network. 'Throughput' PfR learns prefixes based on the highest throughput. 'list' PfR learns prefixes based on a learn list.")


class _CpfrMatchLearnListName_Type(SnmpAdminString):
    """Custom type cpfrMatchLearnListName based on SnmpAdminString"""
    defaultValue = OctetString("")


_CpfrMatchLearnListName_Type.__name__ = "SnmpAdminString"
_CpfrMatchLearnListName_Object = MibTableColumn
cpfrMatchLearnListName = _CpfrMatchLearnListName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 3, 1, 6),
    _CpfrMatchLearnListName_Type()
)
cpfrMatchLearnListName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMatchLearnListName.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMatchLearnListName.setDescription("This object specifies the learn list name used by PfR for learning prefixes. This object is valid when the corresponding cpfrMatchLearnMode object is set to 'list'.")


class _CpfrMatchTCNbarListName_Type(SnmpAdminString):
    """Custom type cpfrMatchTCNbarListName based on SnmpAdminString"""
    defaultValue = OctetString("")


_CpfrMatchTCNbarListName_Type.__name__ = "SnmpAdminString"
_CpfrMatchTCNbarListName_Object = MibTableColumn
cpfrMatchTCNbarListName = _CpfrMatchTCNbarListName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 3, 1, 7),
    _CpfrMatchTCNbarListName_Type()
)
cpfrMatchTCNbarListName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMatchTCNbarListName.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMatchTCNbarListName.setDescription("This object specifies that PfR is to profile traffic destined for prefixes defined in an IP prefix list that match one or more NBAR applications. The applications are predefined with a protocol identifier. This object identifies a set of protocols in cpfrNbarApplListTable.")


class _CpfrMatchTCNbarApplPfxList_Type(SnmpAdminString):
    """Custom type cpfrMatchTCNbarApplPfxList based on SnmpAdminString"""
    defaultValue = OctetString("")


_CpfrMatchTCNbarApplPfxList_Type.__name__ = "SnmpAdminString"
_CpfrMatchTCNbarApplPfxList_Object = MibTableColumn
cpfrMatchTCNbarApplPfxList = _CpfrMatchTCNbarApplPfxList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 3, 1, 8),
    _CpfrMatchTCNbarApplPfxList_Type()
)
cpfrMatchTCNbarApplPfxList.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMatchTCNbarApplPfxList.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMatchTCNbarApplPfxList.setDescription("This object specifies the prefix list to be used by PfR to filter traffic that is learned based on NBAR applications.")


class _CpfrMatchTCPfxInside_Type(TruthValue):
    """Custom type cpfrMatchTCPfxInside based on TruthValue"""
    defaultValue = 2


_CpfrMatchTCPfxInside_Type.__name__ = "TruthValue"
_CpfrMatchTCPfxInside_Object = MibTableColumn
cpfrMatchTCPfxInside = _CpfrMatchTCPfxInside_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 3, 1, 9),
    _CpfrMatchTCPfxInside_Type()
)
cpfrMatchTCPfxInside.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrMatchTCPfxInside.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMatchTCPfxInside.setDescription("This object specifies whether or not the prefixes filtered by the prefix list is inside the internal network.")
_CpfrResolveTable_Object = MibTable
cpfrResolveTable = _CpfrResolveTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 4)
)
if mibBuilder.loadTexts:
    cpfrResolveTable.setStatus("current")
if mibBuilder.loadTexts:
    cpfrResolveTable.setDescription("This table lists the resolver instances created by the system. This table has an expansion dependent relationship on cpfrMapTable, containing zero or more rows for each cpfrMapEntry.")
_CpfrResolveEntry_Object = MibTableRow
cpfrResolveEntry = _CpfrResolveEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 4, 1)
)
cpfrResolveEntry.setIndexNames(
    (0, "CISCO-PFR-MIB", "cpfrResolveIndex"),
)
if mibBuilder.loadTexts:
    cpfrResolveEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpfrResolveEntry.setDescription("An entry in the cpfrResolveTable describes a policy metric and its priority relative to other metrics if multiple metrics are configured for the default policy or under a PfR map. A peer SNMP entity may create a resolver by setting an instance of cpfrResolveRowStatus to 'createAndWait' or 'createAndGo'. Observe that an implementation that does not support these option must specify these limitations in an agent capability statement. Other management entities (e.g., the local console) may create a resolver. In these cases, the system must automatically create a row in the cpfrResolveTable. A peer SNMP entity may destroy a resolver by setting the corresponding instance of cpfrResolveRowStatus to 'destroy'. Observe that an mplementation that does not support this option must specify this limitation in an agent capability statement. Other management entities may destroy a resolver. In these cases, the system must automatically destroy the corresponding row in the cpfrResolveTable. The system automatically destroys rows when the system or EMS/NMS destroys the corresponding entry in cpfrMapTable.")


class _CpfrResolveIndex_Type(Unsigned32):
    """Custom type cpfrResolveIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CpfrResolveIndex_Type.__name__ = "Unsigned32"
_CpfrResolveIndex_Object = MibTableColumn
cpfrResolveIndex = _CpfrResolveIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 4, 1, 1),
    _CpfrResolveIndex_Type()
)
cpfrResolveIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpfrResolveIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpfrResolveIndex.setDescription("This object indicates an arbitrary integer-value that uniquely identifies a PfR resolver.")


class _CpfrResolveStorageType_Type(StorageType):
    """Custom type cpfrResolveStorageType based on StorageType"""
    defaultValue = 3


_CpfrResolveStorageType_Type.__name__ = "StorageType"
_CpfrResolveStorageType_Object = MibTableColumn
cpfrResolveStorageType = _CpfrResolveStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 4, 1, 2),
    _CpfrResolveStorageType_Type()
)
cpfrResolveStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrResolveStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cpfrResolveStorageType.setDescription("This object specifies the memory realization of the row. The following columnar objects are allowed to be writable when the storageType of this entry is permanent(4): cpfrResolvePolicyType, cpfrResolveVariance, cpfrResolveMapIndex, cpfrResolveMapIndex.")
_CpfrResolveRowStatus_Type = RowStatus
_CpfrResolveRowStatus_Object = MibTableColumn
cpfrResolveRowStatus = _CpfrResolveRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 4, 1, 3),
    _CpfrResolveRowStatus_Type()
)
cpfrResolveRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrResolveRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpfrResolveRowStatus.setDescription("This object specifies the status of a row in the resolver table. The following columnar objects must be valid in order to transition the row to the active state: cpfrMCResolvePriority, cpfrResolvePolicyType, cpfrResolveMapIndex, cpfrResolveMapPolicyIndex The following columnar objects can be modified when the row is in the active state: None")


class _CpfrResolvePriority_Type(Unsigned32):
    """Custom type cpfrResolvePriority based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrResolvePriority_Type.__name__ = "Unsigned32"
_CpfrResolvePriority_Object = MibTableColumn
cpfrResolvePriority = _CpfrResolvePriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 4, 1, 4),
    _CpfrResolvePriority_Type()
)
cpfrResolvePriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrResolvePriority.setStatus("current")
if mibBuilder.loadTexts:
    cpfrResolvePriority.setDescription("This object indicates the priority of the resolver.")


class _CpfrResolvePolicyType_Type(PfrResolvePolicyType):
    """Custom type cpfrResolvePolicyType based on PfrResolvePolicyType"""
    defaultValue = 0


_CpfrResolvePolicyType_Type.__name__ = "PfrResolvePolicyType"
_CpfrResolvePolicyType_Object = MibTableColumn
cpfrResolvePolicyType = _CpfrResolvePolicyType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 4, 1, 5),
    _CpfrResolvePolicyType_Type()
)
cpfrResolvePolicyType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrResolvePolicyType.setStatus("current")
if mibBuilder.loadTexts:
    cpfrResolvePolicyType.setDescription("This object indicates the type of this resolver policy.")


class _CpfrResolveVariance_Type(Unsigned32):
    """Custom type cpfrResolveVariance based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrResolveVariance_Type.__name__ = "Unsigned32"
_CpfrResolveVariance_Object = MibTableColumn
cpfrResolveVariance = _CpfrResolveVariance_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 4, 1, 6),
    _CpfrResolveVariance_Type()
)
cpfrResolveVariance.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrResolveVariance.setStatus("current")
if mibBuilder.loadTexts:
    cpfrResolveVariance.setDescription("This object specifies the allowable variance for the policy, as a percentage.")


class _CpfrResolveMapIndex_Type(PfrMapIndexOrZero):
    """Custom type cpfrResolveMapIndex based on PfrMapIndexOrZero"""
    defaultValue = 0


_CpfrResolveMapIndex_Type.__name__ = "PfrMapIndexOrZero"
_CpfrResolveMapIndex_Object = MibTableColumn
cpfrResolveMapIndex = _CpfrResolveMapIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 4, 1, 7),
    _CpfrResolveMapIndex_Type()
)
cpfrResolveMapIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrResolveMapIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpfrResolveMapIndex.setDescription("This object refers to the map Index of PfR map under which this resolver was configured.")
_CpfrResolveMapPolicyIndex_Type = PfrMapPolicyIndex
_CpfrResolveMapPolicyIndex_Object = MibTableColumn
cpfrResolveMapPolicyIndex = _CpfrResolveMapPolicyIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 4, 1, 8),
    _CpfrResolveMapPolicyIndex_Type()
)
cpfrResolveMapPolicyIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrResolveMapPolicyIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpfrResolveMapPolicyIndex.setUnits("0")
if mibBuilder.loadTexts:
    cpfrResolveMapPolicyIndex.setDescription("This object refers to PfR map policy index of PfR map under which this resolver was configured.")
_CpfrLearnTable_Object = MibTable
cpfrLearnTable = _CpfrLearnTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 5)
)
if mibBuilder.loadTexts:
    cpfrLearnTable.setStatus("current")
if mibBuilder.loadTexts:
    cpfrLearnTable.setDescription("This table lists the PfR learn instances created by the system. This table has a one-to-one relationship with cpfrMCTable, containing zero or more rows for each cpfrMCEntry.")
_CpfrLearnEntry_Object = MibTableRow
cpfrLearnEntry = _CpfrLearnEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 5, 1)
)
cpfrLearnEntry.setIndexNames(
    (0, "CISCO-PFR-MIB", "cpfrMCIndex"),
)
if mibBuilder.loadTexts:
    cpfrLearnEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpfrLearnEntry.setDescription("An entry in the cpfrLearnTable describes the configuration and status of a PfR learning policy. A device creates a row in a cpfrLearnTable when PfR learn is enabled. Likewise, such a device destroys a row in the cpfrLearnTable when PfR learn is disabled.")


class _CpfrLearnAggregationType_Type(Integer32):
    """Custom type cpfrLearnAggregationType based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("bgp", 1),
          ("nonBgp", 2),
          ("prefixLength", 3))
    )


_CpfrLearnAggregationType_Type.__name__ = "Integer32"
_CpfrLearnAggregationType_Object = MibTableColumn
cpfrLearnAggregationType = _CpfrLearnAggregationType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 5, 1, 1),
    _CpfrLearnAggregationType_Type()
)
cpfrLearnAggregationType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrLearnAggregationType.setStatus("current")
if mibBuilder.loadTexts:
    cpfrLearnAggregationType.setDescription("This object specifies how a MC aggregates learned prefixes based on traffic type. 'bgp' The bgp keyword configures aggregation based on entries in the BGP routing table. 'nonBgp' The non-bgp keyword configures aggregation based on static routes. 'prefixLength' The prefix-length keyword configures aggregation based on the specified prefix length. The range of values that can be configured for this argument is a prefix mask from 1 to 32. If this command is not specified, the default aggregation is performed based on a /24 prefix length")


class _CpfrLearnAggregationPrefixLen_Type(Unsigned32):
    """Custom type cpfrLearnAggregationPrefixLen based on Unsigned32"""
    defaultValue = 24

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrLearnAggregationPrefixLen_Type.__name__ = "Unsigned32"
_CpfrLearnAggregationPrefixLen_Object = MibTableColumn
cpfrLearnAggregationPrefixLen = _CpfrLearnAggregationPrefixLen_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 5, 1, 2),
    _CpfrLearnAggregationPrefixLen_Type()
)
cpfrLearnAggregationPrefixLen.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrLearnAggregationPrefixLen.setStatus("current")
if mibBuilder.loadTexts:
    cpfrLearnAggregationPrefixLen.setUnits("bits")
if mibBuilder.loadTexts:
    cpfrLearnAggregationPrefixLen.setDescription("This object configures aggregation based on the specified prefix length.")


class _CpfrLearnMethod_Type(Bits):
    """Custom type cpfrLearnMethod based on Bits"""
    namedValues = NamedValues(
        *(("delay", 0),
          ("throughput", 1),
          ("insideBgp", 2))
    )

_CpfrLearnMethod_Type.__name__ = "Bits"
_CpfrLearnMethod_Object = MibTableColumn
cpfrLearnMethod = _CpfrLearnMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 5, 1, 3),
    _CpfrLearnMethod_Type()
)
cpfrLearnMethod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrLearnMethod.setStatus("current")
if mibBuilder.loadTexts:
    cpfrLearnMethod.setDescription("This object specifies the method by which PfR learns prefixes. 'delay' Learn prefixes with the highest round trip delay. 'throughput' Learn prefixes with the highest throughput. 'insideBgp' Learn prefixes inside the network.")


class _CpfrLearnExpireType_Type(Integer32):
    """Custom type cpfrLearnExpireType based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("session", 1),
          ("time", 2))
    )


_CpfrLearnExpireType_Type.__name__ = "Integer32"
_CpfrLearnExpireType_Object = MibTableColumn
cpfrLearnExpireType = _CpfrLearnExpireType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 5, 1, 4),
    _CpfrLearnExpireType_Type()
)
cpfrLearnExpireType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrLearnExpireType.setStatus("current")
if mibBuilder.loadTexts:
    cpfrLearnExpireType.setDescription("This object specifies the length of time that the learned prefixes are kept in the central policy database. 'session' Configures a session-based expiration timer. 'time' Configures a time-based expiration timer.")


class _CpfrLearnExpireSessionNum_Type(Unsigned32):
    """Custom type cpfrLearnExpireSessionNum based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrLearnExpireSessionNum_Type.__name__ = "Unsigned32"
_CpfrLearnExpireSessionNum_Object = MibTableColumn
cpfrLearnExpireSessionNum = _CpfrLearnExpireSessionNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 5, 1, 5),
    _CpfrLearnExpireSessionNum_Type()
)
cpfrLearnExpireSessionNum.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrLearnExpireSessionNum.setStatus("current")
if mibBuilder.loadTexts:
    cpfrLearnExpireSessionNum.setUnits("monitoring periods")
if mibBuilder.loadTexts:
    cpfrLearnExpireSessionNum.setDescription("This object configures a session-based expiration timer. A number from 1 to 65535 can be entered. Each increment represents one monitoring period. The object is valid when cpfrLearnExpireType is configured with session.")


class _CpfrLearnExpireTime_Type(Unsigned32):
    """Custom type cpfrLearnExpireTime based on Unsigned32"""
    defaultValue = 720

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrLearnExpireTime_Type.__name__ = "Unsigned32"
_CpfrLearnExpireTime_Object = MibTableColumn
cpfrLearnExpireTime = _CpfrLearnExpireTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 5, 1, 6),
    _CpfrLearnExpireTime_Type()
)
cpfrLearnExpireTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrLearnExpireTime.setStatus("current")
if mibBuilder.loadTexts:
    cpfrLearnExpireTime.setUnits("minutes")
if mibBuilder.loadTexts:
    cpfrLearnExpireTime.setDescription("This object configures a time-based expiration timer.")


class _CpfrLearnMonitorPeriod_Type(Unsigned32):
    """Custom type cpfrLearnMonitorPeriod based on Unsigned32"""
    defaultValue = 5

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrLearnMonitorPeriod_Type.__name__ = "Unsigned32"
_CpfrLearnMonitorPeriod_Object = MibTableColumn
cpfrLearnMonitorPeriod = _CpfrLearnMonitorPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 5, 1, 7),
    _CpfrLearnMonitorPeriod_Type()
)
cpfrLearnMonitorPeriod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrLearnMonitorPeriod.setStatus("current")
if mibBuilder.loadTexts:
    cpfrLearnMonitorPeriod.setUnits("minutes")
if mibBuilder.loadTexts:
    cpfrLearnMonitorPeriod.setDescription("This object specifies the time period over which a PfR MC learns traffic flows.")


class _CpfrLearnPeriodInterval_Type(Unsigned32):
    """Custom type cpfrLearnPeriodInterval based on Unsigned32"""
    defaultValue = 120

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrLearnPeriodInterval_Type.__name__ = "Unsigned32"
_CpfrLearnPeriodInterval_Object = MibTableColumn
cpfrLearnPeriodInterval = _CpfrLearnPeriodInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 5, 1, 8),
    _CpfrLearnPeriodInterval_Type()
)
cpfrLearnPeriodInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrLearnPeriodInterval.setStatus("current")
if mibBuilder.loadTexts:
    cpfrLearnPeriodInterval.setUnits("minutes")
if mibBuilder.loadTexts:
    cpfrLearnPeriodInterval.setDescription("This object specifies the time interval between prefix monitoring periods.")


class _CpfrLearnPrefixesNumber_Type(Unsigned32):
    """Custom type cpfrLearnPrefixesNumber based on Unsigned32"""
    defaultValue = 1000

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrLearnPrefixesNumber_Type.__name__ = "Unsigned32"
_CpfrLearnPrefixesNumber_Object = MibTableColumn
cpfrLearnPrefixesNumber = _CpfrLearnPrefixesNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 5, 1, 9),
    _CpfrLearnPrefixesNumber_Type()
)
cpfrLearnPrefixesNumber.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrLearnPrefixesNumber.setStatus("current")
if mibBuilder.loadTexts:
    cpfrLearnPrefixesNumber.setUnits("prefixes")
if mibBuilder.loadTexts:
    cpfrLearnPrefixesNumber.setDescription("This object specifies the maximum number of prefixes PfR can learn.")


class _CpfrLearnAggAccesslistName_Type(SnmpAdminString):
    """Custom type cpfrLearnAggAccesslistName based on SnmpAdminString"""
    defaultValue = OctetString("")


_CpfrLearnAggAccesslistName_Type.__name__ = "SnmpAdminString"
_CpfrLearnAggAccesslistName_Object = MibTableColumn
cpfrLearnAggAccesslistName = _CpfrLearnAggAccesslistName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 5, 1, 10),
    _CpfrLearnAggAccesslistName_Type()
)
cpfrLearnAggAccesslistName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrLearnAggAccesslistName.setStatus("current")
if mibBuilder.loadTexts:
    cpfrLearnAggAccesslistName.setDescription("This object specifies a PfR access list to define criteria which PfR uses to aggregate TCs.")


class _CpfrLearnFilterAccessListName_Type(SnmpAdminString):
    """Custom type cpfrLearnFilterAccessListName based on SnmpAdminString"""
    defaultValue = OctetString("")


_CpfrLearnFilterAccessListName_Type.__name__ = "SnmpAdminString"
_CpfrLearnFilterAccessListName_Object = MibTableColumn
cpfrLearnFilterAccessListName = _CpfrLearnFilterAccessListName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 5, 1, 11),
    _CpfrLearnFilterAccessListName_Type()
)
cpfrLearnFilterAccessListName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrLearnFilterAccessListName.setStatus("current")
if mibBuilder.loadTexts:
    cpfrLearnFilterAccessListName.setDescription("This object specifies an access list used to filter TCs learned by PfR.")
_CpfrLearnListTable_Object = MibTable
cpfrLearnListTable = _CpfrLearnListTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 6)
)
if mibBuilder.loadTexts:
    cpfrLearnListTable.setStatus("current")
if mibBuilder.loadTexts:
    cpfrLearnListTable.setDescription("This table lists the learn lists created by the system. This table has an expansion dependent relationship on cpfrLearnTable, containing zero or more rows for each cpfrLearnEntry.")
_CpfrLearnListEntry_Object = MibTableRow
cpfrLearnListEntry = _CpfrLearnListEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 6, 1)
)
cpfrLearnListEntry.setIndexNames(
    (0, "CISCO-PFR-MIB", "cpfrMCIndex"),
    (0, "CISCO-PFR-MIB", "cpfrLearnListIndex"),
)
if mibBuilder.loadTexts:
    cpfrLearnListEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpfrLearnListEntry.setDescription("An entry in the cpfrLearnListTable describes the configuration and status of a PfR learn list. A peer SNMP entity may create a learn list by setting an instance of cpfrLearnListRowStatus to 'createAndWait' or 'createAndGo'. Observe that an implementation that does not support these option must specify these limitations in an agent capability statement. Other management entities (e.g., the local console) may create a learn list. In these cases, the system must automatically create a row in the cpfrLearnListTable. A peer SNMP entity may destroy a learn list by setting the corresponding instance of cpfrLearnListRowStatus to 'destroy'. Observe that an mplementation that does not support this option must specify this limitation in an agent capability statement. Other management entities may destroy a learn list. In these cases, the system must automatically destroy the corresponding row in the cpfrLearnListTable. The system automatically destroys rows when the system or EMS/NMS destroys the corresponding entry in cpfrLearnTable.")
_CpfrLearnListIndex_Type = PfrLearnListIndex
_CpfrLearnListIndex_Object = MibTableColumn
cpfrLearnListIndex = _CpfrLearnListIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 6, 1, 1),
    _CpfrLearnListIndex_Type()
)
cpfrLearnListIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpfrLearnListIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpfrLearnListIndex.setDescription("This object indicates an arbitrary integer-value that uniquely identifies a PfR learn list.")


class _CpfrLearnListStorageType_Type(StorageType):
    """Custom type cpfrLearnListStorageType based on StorageType"""
    defaultValue = 3


_CpfrLearnListStorageType_Type.__name__ = "StorageType"
_CpfrLearnListStorageType_Object = MibTableColumn
cpfrLearnListStorageType = _CpfrLearnListStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 6, 1, 2),
    _CpfrLearnListStorageType_Type()
)
cpfrLearnListStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrLearnListStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cpfrLearnListStorageType.setDescription("This object specifies the memory realization of the row. The following columnar objects are allowed to be writable when the storageType of this entry is permanent(4): cpfrLearnListReferenceName, cpfrLearnListSequenceNum, cpfrLearnListMethod, cpfrLearnListDelayType, cpfrLearnListDelayRelativePercentage, cpfrLearnListDelayThresholdMax, cpfrLearnListAclName, cpfrLearnListFilterPfxName, cpfrLearnListPfxName, cpfrLearnListPfxInside, cpfrLearnListNbarAppl.")
_CpfrLearnListRowStatus_Type = RowStatus
_CpfrLearnListRowStatus_Object = MibTableColumn
cpfrLearnListRowStatus = _CpfrLearnListRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 6, 1, 3),
    _CpfrLearnListRowStatus_Type()
)
cpfrLearnListRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrLearnListRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpfrLearnListRowStatus.setDescription("This object specifies the status of a row in the learn list table. The following columnar objects must be valid in order to transition the row to the active state: cpfrLearnListReferenceName, cpfrLearnListSequenceNum. The following columnar objects can be modified when the row is in the active state: None")


class _CpfrLearnListReferenceName_Type(SnmpAdminString):
    """Custom type cpfrLearnListReferenceName based on SnmpAdminString"""
    defaultValue = OctetString("")


_CpfrLearnListReferenceName_Type.__name__ = "SnmpAdminString"
_CpfrLearnListReferenceName_Object = MibTableColumn
cpfrLearnListReferenceName = _CpfrLearnListReferenceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 6, 1, 4),
    _CpfrLearnListReferenceName_Type()
)
cpfrLearnListReferenceName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrLearnListReferenceName.setStatus("current")
if mibBuilder.loadTexts:
    cpfrLearnListReferenceName.setDescription("This object specifies the reference name of a learn list.")


class _CpfrLearnListSequenceNum_Type(Unsigned32):
    """Custom type cpfrLearnListSequenceNum based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrLearnListSequenceNum_Type.__name__ = "Unsigned32"
_CpfrLearnListSequenceNum_Object = MibTableColumn
cpfrLearnListSequenceNum = _CpfrLearnListSequenceNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 6, 1, 5),
    _CpfrLearnListSequenceNum_Type()
)
cpfrLearnListSequenceNum.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrLearnListSequenceNum.setStatus("current")
if mibBuilder.loadTexts:
    cpfrLearnListSequenceNum.setDescription("This object specifies the sequence number representing a sequence that is used to determine the order in which PfR applies learn list criteria.")


class _CpfrLearnListMethod_Type(Bits):
    """Custom type cpfrLearnListMethod based on Bits"""
    namedValues = NamedValues(
        *(("delay", 0),
          ("throughput", 1),
          ("rsvp", 2))
    )

_CpfrLearnListMethod_Type.__name__ = "Bits"
_CpfrLearnListMethod_Object = MibTableColumn
cpfrLearnListMethod = _CpfrLearnListMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 6, 1, 6),
    _CpfrLearnListMethod_Type()
)
cpfrLearnListMethod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrLearnListMethod.setStatus("current")
if mibBuilder.loadTexts:
    cpfrLearnListMethod.setDescription("This object specifies how PfR learns prefixes. 'delay' Learn prefixes with the highest round trip delay. 'througput' Learn prefixes with the highest throughput. 'rsvp' Learn prefixes on the basis of RSVP.")


class _CpfrLearnListAclName_Type(SnmpAdminString):
    """Custom type cpfrLearnListAclName based on SnmpAdminString"""
    defaultValue = OctetString("")


_CpfrLearnListAclName_Type.__name__ = "SnmpAdminString"
_CpfrLearnListAclName_Object = MibTableColumn
cpfrLearnListAclName = _CpfrLearnListAclName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 6, 1, 7),
    _CpfrLearnListAclName_Type()
)
cpfrLearnListAclName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrLearnListAclName.setStatus("current")
if mibBuilder.loadTexts:
    cpfrLearnListAclName.setDescription("This object specifies the name of the access list to be used by the PfR learn list.")


class _CpfrLearnListPfxName_Type(SnmpAdminString):
    """Custom type cpfrLearnListPfxName based on SnmpAdminString"""
    defaultValue = OctetString("")


_CpfrLearnListPfxName_Type.__name__ = "SnmpAdminString"
_CpfrLearnListPfxName_Object = MibTableColumn
cpfrLearnListPfxName = _CpfrLearnListPfxName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 6, 1, 8),
    _CpfrLearnListPfxName_Type()
)
cpfrLearnListPfxName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrLearnListPfxName.setStatus("current")
if mibBuilder.loadTexts:
    cpfrLearnListPfxName.setDescription("This object specifies the name of the prefix list to be used by the PfR learn list.")


class _CpfrLearnListPfxInside_Type(TruthValue):
    """Custom type cpfrLearnListPfxInside based on TruthValue"""
    defaultValue = 2


_CpfrLearnListPfxInside_Type.__name__ = "TruthValue"
_CpfrLearnListPfxInside_Object = MibTableColumn
cpfrLearnListPfxInside = _CpfrLearnListPfxInside_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 6, 1, 9),
    _CpfrLearnListPfxInside_Type()
)
cpfrLearnListPfxInside.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrLearnListPfxInside.setStatus("current")
if mibBuilder.loadTexts:
    cpfrLearnListPfxInside.setDescription("This object specifies whether PfR should learn prefixes that are inside the network.")


class _CpfrLearnListNbarAppl_Type(SnmpAdminString):
    """Custom type cpfrLearnListNbarAppl based on SnmpAdminString"""
    defaultValue = OctetString("")


_CpfrLearnListNbarAppl_Type.__name__ = "SnmpAdminString"
_CpfrLearnListNbarAppl_Object = MibTableColumn
cpfrLearnListNbarAppl = _CpfrLearnListNbarAppl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 6, 1, 10),
    _CpfrLearnListNbarAppl_Type()
)
cpfrLearnListNbarAppl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrLearnListNbarAppl.setStatus("current")
if mibBuilder.loadTexts:
    cpfrLearnListNbarAppl.setDescription("This object specifies a set of protocols in the cpfrNbarApplListTable that will be used by PfR to learn TCs.")


class _CpfrLearnListFilterPfxName_Type(SnmpAdminString):
    """Custom type cpfrLearnListFilterPfxName based on SnmpAdminString"""
    defaultValue = OctetString("")


_CpfrLearnListFilterPfxName_Type.__name__ = "SnmpAdminString"
_CpfrLearnListFilterPfxName_Object = MibTableColumn
cpfrLearnListFilterPfxName = _CpfrLearnListFilterPfxName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 6, 1, 11),
    _CpfrLearnListFilterPfxName_Type()
)
cpfrLearnListFilterPfxName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrLearnListFilterPfxName.setStatus("current")
if mibBuilder.loadTexts:
    cpfrLearnListFilterPfxName.setDescription("This object specifies the name of the prefix list to be used as a filter for traffic classes to be learned by this learn list.")
_CpfrActiveProbeTable_Object = MibTable
cpfrActiveProbeTable = _CpfrActiveProbeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 7)
)
if mibBuilder.loadTexts:
    cpfrActiveProbeTable.setStatus("current")
if mibBuilder.loadTexts:
    cpfrActiveProbeTable.setDescription("This table lists the active probe instances created by the system. This table has an expansion dependent relationship on cpfrMapTable, containing zero or more rows for each cpfrMapEntry.")
_CpfrActiveProbeEntry_Object = MibTableRow
cpfrActiveProbeEntry = _CpfrActiveProbeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 7, 1)
)
cpfrActiveProbeEntry.setIndexNames(
    (0, "CISCO-PFR-MIB", "cpfrActiveProbeIndex"),
)
if mibBuilder.loadTexts:
    cpfrActiveProbeEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpfrActiveProbeEntry.setDescription("An entry in the cpfrActiveProbeTable describes the configuration and status that directs how PfR active-probes targets. A peer SNMP entity may create an active probe by setting an instance of cpfrActiveProbeRowStatus to 'createAndWait' or 'createAndGo'. Observe that an implementation that does not support these option must specify these limitations in an agent capability statement. Other management entities (e.g., the local console) may create an active probe. In these cases, the system must automatically create a row in the cpfrActiveProbeTable. A peer SNMP entity may destroy an active probe by setting the corresponding instance of cpfrActiveProbeRowStatus to 'destroy'. Observe that an mplementation that does not support this option must specify this limitation in an agent capability statement. Other management entities may destroy an active probe. In these cases, the system must automatically destroy the corresponding row in the cpfrActiveProbeTable. The system automatically destroys rows when the system or EMS/NMS destroys the corresponding entry in cpfrMapTable.")


class _CpfrActiveProbeIndex_Type(Unsigned32):
    """Custom type cpfrActiveProbeIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CpfrActiveProbeIndex_Type.__name__ = "Unsigned32"
_CpfrActiveProbeIndex_Object = MibTableColumn
cpfrActiveProbeIndex = _CpfrActiveProbeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 7, 1, 1),
    _CpfrActiveProbeIndex_Type()
)
cpfrActiveProbeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpfrActiveProbeIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpfrActiveProbeIndex.setDescription("This object indicates an arbitrary integer-value that uniquely identifies an active probe entity in a PfR policy map.")


class _CpfrActiveProbeStorageType_Type(StorageType):
    """Custom type cpfrActiveProbeStorageType based on StorageType"""
    defaultValue = 3


_CpfrActiveProbeStorageType_Type.__name__ = "StorageType"
_CpfrActiveProbeStorageType_Object = MibTableColumn
cpfrActiveProbeStorageType = _CpfrActiveProbeStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 7, 1, 2),
    _CpfrActiveProbeStorageType_Type()
)
cpfrActiveProbeStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrActiveProbeStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cpfrActiveProbeStorageType.setDescription("This object specifies the memory realization of the row. The following columnar objects are allowed to be writable when the storageType of this entry is permanent(4): pfrActiveProbeType, cpfrActiveProbeTargetAddressType, cpfrActiveProbeTargetAddress, cpfrActiveProbeTargetPortNumber, cpfrActiveProbePfrMapIndex, cpfrActiveProbeDscpValue, cpfrActiveProbeCodecName, cpfrActiveProbeMapIndex, cpfrActiveProbeMapPolicyIndex, cpfrActiveProbeAdminStatus.")
_CpfrActiveProbeRowStatus_Type = RowStatus
_CpfrActiveProbeRowStatus_Object = MibTableColumn
cpfrActiveProbeRowStatus = _CpfrActiveProbeRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 7, 1, 3),
    _CpfrActiveProbeRowStatus_Type()
)
cpfrActiveProbeRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrActiveProbeRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpfrActiveProbeRowStatus.setDescription("This object specifies the status of row in the active probe table. The following columnar objects must be valid in order to transition the row to the active state: cpfrActiveProbeType, cpfrActiveProbeTargetAddressType, cpfrActiveProbeTargetAddress, cpfrActiveProbeTargetPortNumber, cpfrActiveProbeMapIndex, cpfrActiveProbeMapPolicyIndex. The following columnar objects can be modified when the row is in the active state: None")


class _CpfrActiveProbeType_Type(Integer32):
    """Custom type cpfrActiveProbeType based on Integer32"""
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
        *(("echo", 1),
          ("jitter", 2),
          ("tcpConn", 3),
          ("udpEcho", 4))
    )


_CpfrActiveProbeType_Type.__name__ = "Integer32"
_CpfrActiveProbeType_Object = MibTableColumn
cpfrActiveProbeType = _CpfrActiveProbeType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 7, 1, 4),
    _CpfrActiveProbeType_Type()
)
cpfrActiveProbeType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrActiveProbeType.setStatus("current")
if mibBuilder.loadTexts:
    cpfrActiveProbeType.setDescription("This object specifies the Type of probe. 'echo' Use Internet Control Message Protocol (ICMP) echo messages (ping) for active probe. 'jitter' Use jitter messages for active probe. 'tcp-conn' Use TCP connection messages for active probe. 'udp-echo' Use User Datagram Protocol (UDP) echo messages for active probe.")
_CpfrActiveProbeTargetAddressType_Type = InetAddressType
_CpfrActiveProbeTargetAddressType_Object = MibTableColumn
cpfrActiveProbeTargetAddressType = _CpfrActiveProbeTargetAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 7, 1, 5),
    _CpfrActiveProbeTargetAddressType_Type()
)
cpfrActiveProbeTargetAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrActiveProbeTargetAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cpfrActiveProbeTargetAddressType.setDescription("This object specifies the type of a target IP address of a prefix to be monitored using the specified type of probe.")
_CpfrActiveProbeTargetAddress_Type = InetAddress
_CpfrActiveProbeTargetAddress_Object = MibTableColumn
cpfrActiveProbeTargetAddress = _CpfrActiveProbeTargetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 7, 1, 6),
    _CpfrActiveProbeTargetAddress_Type()
)
cpfrActiveProbeTargetAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrActiveProbeTargetAddress.setStatus("current")
if mibBuilder.loadTexts:
    cpfrActiveProbeTargetAddress.setDescription("This object specifies target IP address of a prefix to be monitored using the specified type of probe.")
_CpfrActiveProbeTargetPortNumber_Type = CiscoPort
_CpfrActiveProbeTargetPortNumber_Object = MibTableColumn
cpfrActiveProbeTargetPortNumber = _CpfrActiveProbeTargetPortNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 7, 1, 7),
    _CpfrActiveProbeTargetPortNumber_Type()
)
cpfrActiveProbeTargetPortNumber.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrActiveProbeTargetPortNumber.setStatus("current")
if mibBuilder.loadTexts:
    cpfrActiveProbeTargetPortNumber.setDescription("This object specifies the destination port number for the active probe.")
_CpfrActiveProbePfrMapIndex_Type = PfrMapIndexOrZero
_CpfrActiveProbePfrMapIndex_Object = MibTableColumn
cpfrActiveProbePfrMapIndex = _CpfrActiveProbePfrMapIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 7, 1, 8),
    _CpfrActiveProbePfrMapIndex_Type()
)
cpfrActiveProbePfrMapIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrActiveProbePfrMapIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpfrActiveProbePfrMapIndex.setDescription("This object specifies the index of the PfR policy map on which the active probe clause is configured.")


class _CpfrActiveProbeDscpValue_Type(Unsigned32):
    """Custom type cpfrActiveProbeDscpValue based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrActiveProbeDscpValue_Type.__name__ = "Unsigned32"
_CpfrActiveProbeDscpValue_Object = MibTableColumn
cpfrActiveProbeDscpValue = _CpfrActiveProbeDscpValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 7, 1, 9),
    _CpfrActiveProbeDscpValue_Type()
)
cpfrActiveProbeDscpValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrActiveProbeDscpValue.setStatus("current")
if mibBuilder.loadTexts:
    cpfrActiveProbeDscpValue.setDescription("This object indicates the Differentiated Services Code Point (DSCP) value.")


class _CpfrActiveProbeCodecName_Type(Integer32):
    """Custom type cpfrActiveProbeCodecName based on Integer32"""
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
          ("g729a", 3))
    )


_CpfrActiveProbeCodecName_Type.__name__ = "Integer32"
_CpfrActiveProbeCodecName_Object = MibTableColumn
cpfrActiveProbeCodecName = _CpfrActiveProbeCodecName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 7, 1, 10),
    _CpfrActiveProbeCodecName_Type()
)
cpfrActiveProbeCodecName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrActiveProbeCodecName.setStatus("current")
if mibBuilder.loadTexts:
    cpfrActiveProbeCodecName.setDescription("This object specifies the codec value used for Mean Opinion Score (MOS) calculation and only used with the jitter probe type. The codec values must be one of the following, 'g711alaw' G.711 A Law 64000 bps. 'g711ulaw' G.711 U Law 64000 bps. 'g729a' G.729 8000 bps.")
_CpfrActiveProbeMapIndex_Type = PfrMapIndexOrZero
_CpfrActiveProbeMapIndex_Object = MibTableColumn
cpfrActiveProbeMapIndex = _CpfrActiveProbeMapIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 7, 1, 11),
    _CpfrActiveProbeMapIndex_Type()
)
cpfrActiveProbeMapIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrActiveProbeMapIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpfrActiveProbeMapIndex.setDescription("This object specifies the index of a PfR map under which this active probe was configured.")
_CpfrActiveProbeMapPolicyIndex_Type = PfrMapIndexOrZero
_CpfrActiveProbeMapPolicyIndex_Object = MibTableColumn
cpfrActiveProbeMapPolicyIndex = _CpfrActiveProbeMapPolicyIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 7, 1, 12),
    _CpfrActiveProbeMapPolicyIndex_Type()
)
cpfrActiveProbeMapPolicyIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrActiveProbeMapPolicyIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpfrActiveProbeMapPolicyIndex.setDescription("This object specifies the index of a PfR map policy under which this active probe was configured.")


class _CpfrActiveProbeAdminStatus_Type(Integer32):
    """Custom type cpfrActiveProbeAdminStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("assigned", 1),
          ("unassigned", 2),
          ("forced", 3))
    )


_CpfrActiveProbeAdminStatus_Type.__name__ = "Integer32"
_CpfrActiveProbeAdminStatus_Object = MibTableColumn
cpfrActiveProbeAdminStatus = _CpfrActiveProbeAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 7, 1, 13),
    _CpfrActiveProbeAdminStatus_Type()
)
cpfrActiveProbeAdminStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrActiveProbeAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpfrActiveProbeAdminStatus.setDescription("This object specifies whether the probe is assigned to a prefix or not, or is a forced probe configured on a PfR map. 'assigned' Active probe is assigned. 'unassigned' Active probe is unassigned. 'forced' Active probe is sent to forced targets configured in PfR map.")


class _CpfrActiveProbeOperStatus_Type(Integer32):
    """Custom type cpfrActiveProbeOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("running", 1),
          ("notRunning", 2))
    )


_CpfrActiveProbeOperStatus_Type.__name__ = "Integer32"
_CpfrActiveProbeOperStatus_Object = MibTableColumn
cpfrActiveProbeOperStatus = _CpfrActiveProbeOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 7, 1, 14),
    _CpfrActiveProbeOperStatus_Type()
)
cpfrActiveProbeOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrActiveProbeOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpfrActiveProbeOperStatus.setDescription("This object indicates the current status of an active probe. 'running' Active probe is running. 'notrunning' Active probe is not running.")
_CpfrActiveProbeAssignedPfxAddressType_Type = InetAddressType
_CpfrActiveProbeAssignedPfxAddressType_Object = MibTableColumn
cpfrActiveProbeAssignedPfxAddressType = _CpfrActiveProbeAssignedPfxAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 7, 1, 15),
    _CpfrActiveProbeAssignedPfxAddressType_Type()
)
cpfrActiveProbeAssignedPfxAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrActiveProbeAssignedPfxAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cpfrActiveProbeAssignedPfxAddressType.setDescription("This object indicates the type of assigned prefix address.")
_CpfrActiveProbeAssignedPfxAddress_Type = InetAddress
_CpfrActiveProbeAssignedPfxAddress_Object = MibTableColumn
cpfrActiveProbeAssignedPfxAddress = _CpfrActiveProbeAssignedPfxAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 7, 1, 16),
    _CpfrActiveProbeAssignedPfxAddress_Type()
)
cpfrActiveProbeAssignedPfxAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrActiveProbeAssignedPfxAddress.setStatus("current")
if mibBuilder.loadTexts:
    cpfrActiveProbeAssignedPfxAddress.setDescription("This object indicates the assigned prefix address.")


class _CpfrActiveProbeAssignedPfxLen_Type(Unsigned32):
    """Custom type cpfrActiveProbeAssignedPfxLen based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrActiveProbeAssignedPfxLen_Type.__name__ = "Unsigned32"
_CpfrActiveProbeAssignedPfxLen_Object = MibTableColumn
cpfrActiveProbeAssignedPfxLen = _CpfrActiveProbeAssignedPfxLen_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 7, 1, 17),
    _CpfrActiveProbeAssignedPfxLen_Type()
)
cpfrActiveProbeAssignedPfxLen.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrActiveProbeAssignedPfxLen.setStatus("current")
if mibBuilder.loadTexts:
    cpfrActiveProbeAssignedPfxLen.setDescription("This object indicates the length of the assigned prefix address.")


class _CpfrActiveProbeMethod_Type(Integer32):
    """Custom type cpfrActiveProbeMethod based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("learned", 1),
          ("configured", 2))
    )


_CpfrActiveProbeMethod_Type.__name__ = "Integer32"
_CpfrActiveProbeMethod_Object = MibTableColumn
cpfrActiveProbeMethod = _CpfrActiveProbeMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 7, 1, 18),
    _CpfrActiveProbeMethod_Type()
)
cpfrActiveProbeMethod.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrActiveProbeMethod.setStatus("current")
if mibBuilder.loadTexts:
    cpfrActiveProbeMethod.setDescription("This object indicates how an active probe is entered into the PfR system. 'learned' Active probe is triggered when PfR learns TCs. 'configured' Active probe is forced by CLI command.")
_CpfrBRTable_Object = MibTable
cpfrBRTable = _CpfrBRTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 8)
)
if mibBuilder.loadTexts:
    cpfrBRTable.setStatus("current")
if mibBuilder.loadTexts:
    cpfrBRTable.setDescription("This table lists the border router (BR) instances created by the system. This table has an expansion dependent relationship on the cpfrMCTable, containing zero or more rows for each cpfrMCEntry.")
_CpfrBREntry_Object = MibTableRow
cpfrBREntry = _CpfrBREntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 8, 1)
)
cpfrBREntry.setIndexNames(
    (0, "CISCO-PFR-MIB", "cpfrMCIndex"),
    (0, "CISCO-PFR-MIB", "cpfrBRIndex"),
)
if mibBuilder.loadTexts:
    cpfrBREntry.setStatus("current")
if mibBuilder.loadTexts:
    cpfrBREntry.setDescription("An entry in the cpfrBRTable describes the configuration and status of one PfR BR. A peer SNMP entity may create a BR by setting an instance of cpfrBRRowStatus to 'createAndWait' or 'createAndGo'. Observe that an implementation that does not support these option must specify these limitations in an agent capability statement. Other management entities (e.g., the local console) may create an exit. In these cases, the system must automatically create a row in the cpfrBRTable. A peer SNMP entity may destroy a BR by setting the corresponding instance of cpfrBRRowStatus to 'destroy'. Observe that an implementation that does not support this option must specify this limitation in an agent capability statement. Other management entities may destroy a BR. In these cases, the system must automatically destroy the corresponding row in the cpfrBRTable. The system automatically destroys rows when the system or EMS/NMS destroys the corresponding entry in cpfrMCEntry.")
_CpfrBRIndex_Type = PfrBorderRouterIndex
_CpfrBRIndex_Object = MibTableColumn
cpfrBRIndex = _CpfrBRIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 8, 1, 1),
    _CpfrBRIndex_Type()
)
cpfrBRIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpfrBRIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpfrBRIndex.setDescription("This object indicates an arbitrary integer-value that uniquely identifies a PfR BR.")


class _CpfrBRStorageType_Type(StorageType):
    """Custom type cpfrBRStorageType based on StorageType"""
    defaultValue = 3


_CpfrBRStorageType_Type.__name__ = "StorageType"
_CpfrBRStorageType_Object = MibTableColumn
cpfrBRStorageType = _CpfrBRStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 8, 1, 2),
    _CpfrBRStorageType_Type()
)
cpfrBRStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrBRStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cpfrBRStorageType.setDescription("This object specifies the memory realization of the row. The following columnar objects are allowed to be writable when the storageType of this entry is permanent(4): cpfrBRAddressType, cpfrBRAddress, cpfrBRKeyName.")
_CpfrBRRowStatus_Type = RowStatus
_CpfrBRRowStatus_Object = MibTableColumn
cpfrBRRowStatus = _CpfrBRRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 8, 1, 3),
    _CpfrBRRowStatus_Type()
)
cpfrBRRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrBRRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpfrBRRowStatus.setDescription("This object specifies the status of a row in the BR table. The following columnar objects must be valid in order to transition the row to the active state: None. The following columnar objects can be modified when the row is in the active state: None")
_CpfrBRAddressType_Type = InetAddressType
_CpfrBRAddressType_Object = MibTableColumn
cpfrBRAddressType = _CpfrBRAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 8, 1, 4),
    _CpfrBRAddressType_Type()
)
cpfrBRAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrBRAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cpfrBRAddressType.setDescription("This object specifies the IP address type of a PfR BR.")
_CpfrBRAddress_Type = InetAddress
_CpfrBRAddress_Object = MibTableColumn
cpfrBRAddress = _CpfrBRAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 8, 1, 5),
    _CpfrBRAddress_Type()
)
cpfrBRAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrBRAddress.setStatus("current")
if mibBuilder.loadTexts:
    cpfrBRAddress.setDescription("This object specifies the IP address of a PfR BR")


class _CpfrBRKeyName_Type(SnmpAdminString):
    """Custom type cpfrBRKeyName based on SnmpAdminString"""
    defaultValue = OctetString("")


_CpfrBRKeyName_Type.__name__ = "SnmpAdminString"
_CpfrBRKeyName_Object = MibTableColumn
cpfrBRKeyName = _CpfrBRKeyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 8, 1, 6),
    _CpfrBRKeyName_Type()
)
cpfrBRKeyName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrBRKeyName.setStatus("current")
if mibBuilder.loadTexts:
    cpfrBRKeyName.setDescription("This object specifies the key used to authenticate communication between the BR and the MC. The authentication key must be specified during the initial configuration to establish communication, but is not required to enter PfR managed BR configuration mode.")


class _CpfrBROperStatus_Type(Integer32):
    """Custom type cpfrBROperStatus based on Integer32"""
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


_CpfrBROperStatus_Type.__name__ = "Integer32"
_CpfrBROperStatus_Object = MibTableColumn
cpfrBROperStatus = _CpfrBROperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 8, 1, 7),
    _CpfrBROperStatus_Type()
)
cpfrBROperStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrBROperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpfrBROperStatus.setDescription("This object indicates the operational status of PfR BR. 'active' BR is active. 'inactive' BR is inactive.")


class _CpfrBRConnStatus_Type(Integer32):
    """Custom type cpfrBRConnStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2))
    )


_CpfrBRConnStatus_Type.__name__ = "Integer32"
_CpfrBRConnStatus_Object = MibTableColumn
cpfrBRConnStatus = _CpfrBRConnStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 8, 1, 8),
    _CpfrBRConnStatus_Type()
)
cpfrBRConnStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrBRConnStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpfrBRConnStatus.setDescription("This object indicates the connection status between BR and MC. 'up' BR is successfully connected to the MC. 'down' BR is not connected to the MC.")
_CpfrBRUpTime_Type = TimeTicks
_CpfrBRUpTime_Object = MibTableColumn
cpfrBRUpTime = _CpfrBRUpTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 8, 1, 9),
    _CpfrBRUpTime_Type()
)
cpfrBRUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrBRUpTime.setStatus("current")
if mibBuilder.loadTexts:
    cpfrBRUpTime.setDescription("This object indicates the length of time that the connection with the MC has been up.")


class _CpfrBRConnFailureReason_Type(Integer32):
    """Custom type cpfrBRConnFailureReason based on Integer32"""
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
        *(("versionMismatch", 1),
          ("none", 2),
          ("authFailure", 3),
          ("socketError", 4),
          ("timerExpired", 5))
    )


_CpfrBRConnFailureReason_Type.__name__ = "Integer32"
_CpfrBRConnFailureReason_Object = MibTableColumn
cpfrBRConnFailureReason = _CpfrBRConnFailureReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 8, 1, 10),
    _CpfrBRConnFailureReason_Type()
)
cpfrBRConnFailureReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrBRConnFailureReason.setStatus("current")
if mibBuilder.loadTexts:
    cpfrBRConnFailureReason.setDescription("This object indicates the reason why the connection status between the BR and MC fails. 'versionmismatch' The software version between MC and BR does not match. 'none' No failure reason. 'authFailure' authentication failed. 'socketError' socket was closed with an error. 'timerExpired' connection was closed with keepalive timer expiration.")
_CpfrBRAuthFailCount_Type = Counter32
_CpfrBRAuthFailCount_Object = MibTableColumn
cpfrBRAuthFailCount = _CpfrBRAuthFailCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 8, 1, 11),
    _CpfrBRAuthFailCount_Type()
)
cpfrBRAuthFailCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrBRAuthFailCount.setStatus("current")
if mibBuilder.loadTexts:
    cpfrBRAuthFailCount.setDescription("This object indicates the number of authentication failures between the MC and the BR.")
_CpfrExitTable_Object = MibTable
cpfrExitTable = _CpfrExitTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9)
)
if mibBuilder.loadTexts:
    cpfrExitTable.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitTable.setDescription("This table lists the PfR exit instances created by the system. This table has an expansion dependent relationship on the cpfrBRTable, containing zero or more rows for each cpfrBREntry.")
_CpfrExitEntry_Object = MibTableRow
cpfrExitEntry = _CpfrExitEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1)
)
cpfrExitEntry.setIndexNames(
    (0, "CISCO-PFR-MIB", "cpfrMCIndex"),
    (0, "CISCO-PFR-MIB", "cpfrBRIndex"),
    (0, "CISCO-PFR-MIB", "cpfrExitIndex"),
)
if mibBuilder.loadTexts:
    cpfrExitEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitEntry.setDescription("An entry in the cpfrExitTable describes the configuration and status of one PfR monitored/controlled exit. A peer SNMP entity may create an exit for PfR BR by setting an instance of cpfrLinkGroupRowStatus to 'createAndWait' or 'createAndGo'. Observe that an implementation that does not support these option must specify these limitations in an agent capability statement. Other management entities (e.g., the local console) may create an exit for a PfR BR. In these cases, the system must automatically create a row in the cpfrExitTable. A peer SNMP entity may destroy an exit from a PfR BR by setting the corresponding instance of cpfrExitRowStatus to 'destroy'. Observe that an implementation that does not support this option must specify this limitation in an agent capability statement. Other management entities may destroy an exit from a PfR BR. In these cases, the system must automatically destroy the corresponding row in the cpfrExitTable. The system automatically destroys rows when the system or EMS/NMS destroys the corresponding entry in cpfrBREntry.")
_CpfrExitIndex_Type = PfrExitIndex
_CpfrExitIndex_Object = MibTableColumn
cpfrExitIndex = _CpfrExitIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 1),
    _CpfrExitIndex_Type()
)
cpfrExitIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpfrExitIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitIndex.setDescription("This object indicates an arbitrary integer-value that uniquely identifies a PfR monitored/controlled exit.")


class _CpfrExitStorageType_Type(StorageType):
    """Custom type cpfrExitStorageType based on StorageType"""
    defaultValue = 3


_CpfrExitStorageType_Type.__name__ = "StorageType"
_CpfrExitStorageType_Object = MibTableColumn
cpfrExitStorageType = _CpfrExitStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 2),
    _CpfrExitStorageType_Type()
)
cpfrExitStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrExitStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitStorageType.setDescription("This object specifies the memory realization of the row. The following columnar objects are allowed to be writable when the storageType of this entry is permanent(4): cpfrExitName, cpfrExitType, cpfrDowngradeBgpCommunity, cpfrExitMaxUtilRxType, cpfrExitMURxAbsolute, cpfrExitMURxPercentage , cpfrExitMaxUtilTxType, cpfrExitMUTxAbsolute, cpfrExitMUTxPercentage, cpfrExitCostCalcMethod, cpfrExitCostDiscard, cpfrExitCostDiscardType, cpfrExitCostDiscardAbsolute, cpfrExitCostDiscardPercent, cpfrExitCostEndDayOfMonth, cpfrExitCostEndOffset, cpfrExitCostFixedFeeCost, cpfrExitCostNickName, cpfrExitCostSamplingPeriod, cpfrExitCostRollupPeriod, cpfrExitCostSummerTimeStart, cpfrExitCostSummerTimeOffset, cpfrExitCostSummerTimeEnd.")
_CpfrExitRowStatus_Type = RowStatus
_CpfrExitRowStatus_Object = MibTableColumn
cpfrExitRowStatus = _CpfrExitRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 3),
    _CpfrExitRowStatus_Type()
)
cpfrExitRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrExitRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitRowStatus.setDescription("This object specifies the status of a row in the exit table. The following columnar objects must be valid in order to transition the row to the active state: cpfrExitName, cpfrExitType. The following columnar objects can be modified when the row is in the active state: None")


class _CpfrExitName_Type(SnmpAdminString):
    """Custom type cpfrExitName based on SnmpAdminString"""
    defaultValue = OctetString("")


_CpfrExitName_Type.__name__ = "SnmpAdminString"
_CpfrExitName_Object = MibTableColumn
cpfrExitName = _CpfrExitName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 4),
    _CpfrExitName_Type()
)
cpfrExitName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrExitName.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitName.setDescription("This object specifies the name of a PfR controlled interface on a BR.")


class _CpfrExitType_Type(Integer32):
    """Custom type cpfrExitType based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("internal", 1),
          ("external", 2))
    )


_CpfrExitType_Type.__name__ = "Integer32"
_CpfrExitType_Object = MibTableColumn
cpfrExitType = _CpfrExitType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 5),
    _CpfrExitType_Type()
)
cpfrExitType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrExitType.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitType.setDescription("This object specifies the exit type. 'internal' The interface is an internal interface. Internal interfaces are used for communication between BRs. 'external' The interface is an external interface. External interfaces are used for active and passive monitoring and traffic forwarding.")


class _CpfrDowngradeBgpCommunity_Type(Unsigned32):
    """Custom type cpfrDowngradeBgpCommunity based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrDowngradeBgpCommunity_Type.__name__ = "Unsigned32"
_CpfrDowngradeBgpCommunity_Object = MibTableColumn
cpfrDowngradeBgpCommunity = _CpfrDowngradeBgpCommunity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 6),
    _CpfrDowngradeBgpCommunity_Type()
)
cpfrDowngradeBgpCommunity.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrDowngradeBgpCommunity.setStatus("current")
if mibBuilder.loadTexts:
    cpfrDowngradeBgpCommunity.setDescription("This object specifies a BGP prepend community number attached to an inside prefix BGP advertisement from the network to another autonomous system. The BGP prepend community will increase the number of autonomous system hops in the advertisement of the inside prefix to other autonomous systems.")


class _CpfrExitMaxUtilRxType_Type(PfrMetricPolicyType):
    """Custom type cpfrExitMaxUtilRxType based on PfrMetricPolicyType"""
    defaultValue = 1


_CpfrExitMaxUtilRxType_Type.__name__ = "PfrMetricPolicyType"
_CpfrExitMaxUtilRxType_Object = MibTableColumn
cpfrExitMaxUtilRxType = _CpfrExitMaxUtilRxType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 7),
    _CpfrExitMaxUtilRxType_Type()
)
cpfrExitMaxUtilRxType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrExitMaxUtilRxType.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitMaxUtilRxType.setDescription("This object specifies the maximum utilization configuration type for incoming traffic over a single PfR exit.")


class _CpfrExitMaxUtilRxAbsolute_Type(Unsigned32):
    """Custom type cpfrExitMaxUtilRxAbsolute based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrExitMaxUtilRxAbsolute_Type.__name__ = "Unsigned32"
_CpfrExitMaxUtilRxAbsolute_Object = MibTableColumn
cpfrExitMaxUtilRxAbsolute = _CpfrExitMaxUtilRxAbsolute_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 8),
    _CpfrExitMaxUtilRxAbsolute_Type()
)
cpfrExitMaxUtilRxAbsolute.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrExitMaxUtilRxAbsolute.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitMaxUtilRxAbsolute.setUnits("Kbps")
if mibBuilder.loadTexts:
    cpfrExitMaxUtilRxAbsolute.setDescription("This object specifies the maximum utilization on a PfR managed entrance link to an absolute value.")


class _CpfrExitMaxUtilRxPercentage_Type(Unsigned32):
    """Custom type cpfrExitMaxUtilRxPercentage based on Unsigned32"""
    defaultValue = 75

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CpfrExitMaxUtilRxPercentage_Type.__name__ = "Unsigned32"
_CpfrExitMaxUtilRxPercentage_Object = MibTableColumn
cpfrExitMaxUtilRxPercentage = _CpfrExitMaxUtilRxPercentage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 9),
    _CpfrExitMaxUtilRxPercentage_Type()
)
cpfrExitMaxUtilRxPercentage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrExitMaxUtilRxPercentage.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitMaxUtilRxPercentage.setUnits("percent")
if mibBuilder.loadTexts:
    cpfrExitMaxUtilRxPercentage.setDescription("This object specifies the maximum utilization on a PfR managed entrance link to a bandwidth percentage.")


class _CpfrExitMaxUtilTxType_Type(PfrMetricPolicyType):
    """Custom type cpfrExitMaxUtilTxType based on PfrMetricPolicyType"""
    defaultValue = 1


_CpfrExitMaxUtilTxType_Type.__name__ = "PfrMetricPolicyType"
_CpfrExitMaxUtilTxType_Object = MibTableColumn
cpfrExitMaxUtilTxType = _CpfrExitMaxUtilTxType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 10),
    _CpfrExitMaxUtilTxType_Type()
)
cpfrExitMaxUtilTxType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrExitMaxUtilTxType.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitMaxUtilTxType.setDescription("This object specifies the maximum utilization configuration type for traffic over a single PfR managed exit.")


class _CpfrExitMaxUtilTxAbsolute_Type(Unsigned32):
    """Custom type cpfrExitMaxUtilTxAbsolute based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrExitMaxUtilTxAbsolute_Type.__name__ = "Unsigned32"
_CpfrExitMaxUtilTxAbsolute_Object = MibTableColumn
cpfrExitMaxUtilTxAbsolute = _CpfrExitMaxUtilTxAbsolute_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 11),
    _CpfrExitMaxUtilTxAbsolute_Type()
)
cpfrExitMaxUtilTxAbsolute.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrExitMaxUtilTxAbsolute.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitMaxUtilTxAbsolute.setUnits("Kbps")
if mibBuilder.loadTexts:
    cpfrExitMaxUtilTxAbsolute.setDescription("This object indicates the maximum utilization on a PfR managed exit link to an absolute value.")


class _CpfrExitMaxUtilTxPercentage_Type(Unsigned32):
    """Custom type cpfrExitMaxUtilTxPercentage based on Unsigned32"""
    defaultValue = 75

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CpfrExitMaxUtilTxPercentage_Type.__name__ = "Unsigned32"
_CpfrExitMaxUtilTxPercentage_Object = MibTableColumn
cpfrExitMaxUtilTxPercentage = _CpfrExitMaxUtilTxPercentage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 12),
    _CpfrExitMaxUtilTxPercentage_Type()
)
cpfrExitMaxUtilTxPercentage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrExitMaxUtilTxPercentage.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitMaxUtilTxPercentage.setUnits("percent")
if mibBuilder.loadTexts:
    cpfrExitMaxUtilTxPercentage.setDescription("This object specifies the maximum utilization on a PfR managed exit link to a bandwidth percentage.")


class _CpfrExitCostCalcMethod_Type(Integer32):
    """Custom type cpfrExitCostCalcMethod based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("combined", 1),
          ("separate", 2),
          ("sum", 3))
    )


_CpfrExitCostCalcMethod_Type.__name__ = "Integer32"
_CpfrExitCostCalcMethod_Object = MibTableColumn
cpfrExitCostCalcMethod = _CpfrExitCostCalcMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 13),
    _CpfrExitCostCalcMethod_Type()
)
cpfrExitCostCalcMethod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrExitCostCalcMethod.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitCostCalcMethod.setDescription("This object indicates how the fee for a particular exit is calculated. 'combined' Specifies billing based on combined egress and ingress rollup samples. 'separate' Specifies billing based on separate egress and ingress rollup samples. 'sum' Specifies billing based on egress and ingress rollup samples that are added and then combined.")


class _CpfrExitCostDiscard_Type(Integer32):
    """Custom type cpfrExitCostDiscard based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("daily", 1),
          ("monthly", 2))
    )


_CpfrExitCostDiscard_Type.__name__ = "Integer32"
_CpfrExitCostDiscard_Object = MibTableColumn
cpfrExitCostDiscard = _CpfrExitCostDiscard_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 14),
    _CpfrExitCostDiscard_Type()
)
cpfrExitCostDiscard.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrExitCostDiscard.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitCostDiscard.setDescription("This object specifies how often rollup samples are discarded. 'daily' Rollup samples are discarded every day. 'monthly' Rollup samples are discarded every month.")


class _CpfrExitCostDiscardType_Type(Integer32):
    """Custom type cpfrExitCostDiscardType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("absolute", 1),
          ("percent", 2))
    )


_CpfrExitCostDiscardType_Type.__name__ = "Integer32"
_CpfrExitCostDiscardType_Object = MibTableColumn
cpfrExitCostDiscardType = _CpfrExitCostDiscardType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 15),
    _CpfrExitCostDiscardType_Type()
)
cpfrExitCostDiscardType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrExitCostDiscardType.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitCostDiscardType.setDescription("This object specifies the threshold value types for cost discard. 'absolute' Absolute value configured in cpfrExitCostDiscardAbsolute object will be used. 'percent' Percent value configured in cpfrExitCostDiscardPercent object will be used.")


class _CpfrExitCostDiscardAbsolute_Type(Unsigned32):
    """Custom type cpfrExitCostDiscardAbsolute based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrExitCostDiscardAbsolute_Type.__name__ = "Unsigned32"
_CpfrExitCostDiscardAbsolute_Object = MibTableColumn
cpfrExitCostDiscardAbsolute = _CpfrExitCostDiscardAbsolute_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 16),
    _CpfrExitCostDiscardAbsolute_Type()
)
cpfrExitCostDiscardAbsolute.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrExitCostDiscardAbsolute.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitCostDiscardAbsolute.setUnits("samples")
if mibBuilder.loadTexts:
    cpfrExitCostDiscardAbsolute.setDescription("This object specifies an absolute number of rollup samples to be discarded.")


class _CpfrExitCostDiscardPercent_Type(Unsigned32):
    """Custom type cpfrExitCostDiscardPercent based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 99),
    )


_CpfrExitCostDiscardPercent_Type.__name__ = "Unsigned32"
_CpfrExitCostDiscardPercent_Object = MibTableColumn
cpfrExitCostDiscardPercent = _CpfrExitCostDiscardPercent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 17),
    _CpfrExitCostDiscardPercent_Type()
)
cpfrExitCostDiscardPercent.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrExitCostDiscardPercent.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitCostDiscardPercent.setUnits("percent")
if mibBuilder.loadTexts:
    cpfrExitCostDiscardPercent.setDescription("This object specifies what percentage of the rollup samples should be discarded when calculating the exit cost.")


class _CpfrExitCostEndDayOfMonth_Type(Unsigned32):
    """Custom type cpfrExitCostEndDayOfMonth based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 31),
    )


_CpfrExitCostEndDayOfMonth_Type.__name__ = "Unsigned32"
_CpfrExitCostEndDayOfMonth_Object = MibTableColumn
cpfrExitCostEndDayOfMonth = _CpfrExitCostEndDayOfMonth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 18),
    _CpfrExitCostEndDayOfMonth_Type()
)
cpfrExitCostEndDayOfMonth.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrExitCostEndDayOfMonth.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitCostEndDayOfMonth.setDescription("This object specifies the end billing date.")


class _CpfrExitCostEndOffsetType_Type(Integer32):
    """Custom type cpfrExitCostEndOffsetType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("positive", 1),
          ("negative", 2))
    )


_CpfrExitCostEndOffsetType_Type.__name__ = "Integer32"
_CpfrExitCostEndOffsetType_Object = MibTableColumn
cpfrExitCostEndOffsetType = _CpfrExitCostEndOffsetType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 19),
    _CpfrExitCostEndOffsetType_Type()
)
cpfrExitCostEndOffsetType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrExitCostEndOffsetType.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitCostEndOffsetType.setDescription("This object indicates the cpfrExitCostEndOffset is before or after cpfrExitCostEndDayOfMonth. 'positive' time After cpfrExitCostEndDayOfMonth. 'negative' time before cpfrExitCostEndDayOfMonth.")
_CpfrExitCostEndOffset_Type = TimeInterval
_CpfrExitCostEndOffset_Object = MibTableColumn
cpfrExitCostEndOffset = _CpfrExitCostEndOffset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 20),
    _CpfrExitCostEndOffset_Type()
)
cpfrExitCostEndOffset.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrExitCostEndOffset.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitCostEndOffset.setDescription("This object indicates an offset in hours and minutes, allowing you to compensate for time zone differences.")


class _CpfrExitCostFixedFeeCost_Type(Unsigned32):
    """Custom type cpfrExitCostFixedFeeCost based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrExitCostFixedFeeCost_Type.__name__ = "Unsigned32"
_CpfrExitCostFixedFeeCost_Object = MibTableColumn
cpfrExitCostFixedFeeCost = _CpfrExitCostFixedFeeCost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 21),
    _CpfrExitCostFixedFeeCost_Type()
)
cpfrExitCostFixedFeeCost.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrExitCostFixedFeeCost.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitCostFixedFeeCost.setUnits("dollars")
if mibBuilder.loadTexts:
    cpfrExitCostFixedFeeCost.setDescription("This object specifies a non-usage based fixed fee.")


class _CpfrExitCostNickName_Type(SnmpAdminString):
    """Custom type cpfrExitCostNickName based on SnmpAdminString"""
    defaultValue = OctetString("")


_CpfrExitCostNickName_Type.__name__ = "SnmpAdminString"
_CpfrExitCostNickName_Object = MibTableColumn
cpfrExitCostNickName = _CpfrExitCostNickName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 22),
    _CpfrExitCostNickName_Type()
)
cpfrExitCostNickName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrExitCostNickName.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitCostNickName.setDescription("This object specifies a nickname for the cost structure.")


class _CpfrExitCostSamplingPeriod_Type(Unsigned32):
    """Custom type cpfrExitCostSamplingPeriod based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrExitCostSamplingPeriod_Type.__name__ = "Unsigned32"
_CpfrExitCostSamplingPeriod_Object = MibTableColumn
cpfrExitCostSamplingPeriod = _CpfrExitCostSamplingPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 23),
    _CpfrExitCostSamplingPeriod_Type()
)
cpfrExitCostSamplingPeriod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrExitCostSamplingPeriod.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitCostSamplingPeriod.setUnits("minutes")
if mibBuilder.loadTexts:
    cpfrExitCostSamplingPeriod.setDescription("This object specifies the sampling period.")


class _CpfrExitCostRollupPeriod_Type(Unsigned32):
    """Custom type cpfrExitCostRollupPeriod based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrExitCostRollupPeriod_Type.__name__ = "Unsigned32"
_CpfrExitCostRollupPeriod_Object = MibTableColumn
cpfrExitCostRollupPeriod = _CpfrExitCostRollupPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 24),
    _CpfrExitCostRollupPeriod_Type()
)
cpfrExitCostRollupPeriod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrExitCostRollupPeriod.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitCostRollupPeriod.setUnits("minutes")
if mibBuilder.loadTexts:
    cpfrExitCostRollupPeriod.setDescription("This object specifies that samples are rolled up at the interval specified for the minutes argument. This value must be greater than or equal to the corresponding instance of cpfrExitCostSamplingPeriod.")
_CpfrExitCostSummerTimeStart_Type = DateAndTime
_CpfrExitCostSummerTimeStart_Object = MibTableColumn
cpfrExitCostSummerTimeStart = _CpfrExitCostSummerTimeStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 25),
    _CpfrExitCostSummerTimeStart_Type()
)
cpfrExitCostSummerTimeStart.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrExitCostSummerTimeStart.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitCostSummerTimeStart.setDescription("This object indicates the date and time when the daylight savings time starts.")


class _CpfrExitCostSummerTimeOffset_Type(Unsigned32):
    """Custom type cpfrExitCostSummerTimeOffset based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 120),
    )


_CpfrExitCostSummerTimeOffset_Type.__name__ = "Unsigned32"
_CpfrExitCostSummerTimeOffset_Object = MibTableColumn
cpfrExitCostSummerTimeOffset = _CpfrExitCostSummerTimeOffset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 26),
    _CpfrExitCostSummerTimeOffset_Type()
)
cpfrExitCostSummerTimeOffset.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrExitCostSummerTimeOffset.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitCostSummerTimeOffset.setUnits("minutes")
if mibBuilder.loadTexts:
    cpfrExitCostSummerTimeOffset.setDescription("This object specifies the offset added in the spring and subtracted in the fall.")
_CpfrExitCostSummerTimeEnd_Type = DateAndTime
_CpfrExitCostSummerTimeEnd_Object = MibTableColumn
cpfrExitCostSummerTimeEnd = _CpfrExitCostSummerTimeEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 27),
    _CpfrExitCostSummerTimeEnd_Type()
)
cpfrExitCostSummerTimeEnd.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrExitCostSummerTimeEnd.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitCostSummerTimeEnd.setDescription("This object indicates the date and time when daylight saving time comes to an end.")
_CpfrExitCapacity_Type = CounterBasedGauge64
_CpfrExitCapacity_Object = MibTableColumn
cpfrExitCapacity = _CpfrExitCapacity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 28),
    _CpfrExitCapacity_Type()
)
cpfrExitCapacity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrExitCapacity.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitCapacity.setUnits("Kbps")
if mibBuilder.loadTexts:
    cpfrExitCapacity.setDescription("This object indicates the capacity of the interface.")
_CpfrExitRxBandwidth_Type = CounterBasedGauge64
_CpfrExitRxBandwidth_Object = MibTableColumn
cpfrExitRxBandwidth = _CpfrExitRxBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 29),
    _CpfrExitRxBandwidth_Type()
)
cpfrExitRxBandwidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrExitRxBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitRxBandwidth.setUnits("Kbps")
if mibBuilder.loadTexts:
    cpfrExitRxBandwidth.setDescription("This object indicates the receive bandwidth as configured on the interface.")
_CpfrExitTxBandwidth_Type = CounterBasedGauge64
_CpfrExitTxBandwidth_Object = MibTableColumn
cpfrExitTxBandwidth = _CpfrExitTxBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 30),
    _CpfrExitTxBandwidth_Type()
)
cpfrExitTxBandwidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrExitTxBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitTxBandwidth.setUnits("Kbps")
if mibBuilder.loadTexts:
    cpfrExitTxBandwidth.setDescription("This object indicates the transmit bandwidth as configured on the interface.")


class _CpfrExitTxLoad_Type(Gauge32):
    """Custom type cpfrExitTxLoad based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrExitTxLoad_Type.__name__ = "Gauge32"
_CpfrExitTxLoad_Object = MibTableColumn
cpfrExitTxLoad = _CpfrExitTxLoad_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 31),
    _CpfrExitTxLoad_Type()
)
cpfrExitTxLoad.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrExitTxLoad.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitTxLoad.setUnits("percent")
if mibBuilder.loadTexts:
    cpfrExitTxLoad.setDescription("This object indicates the transmit load of the exit.")


class _CpfrExitRxLoad_Type(Gauge32):
    """Custom type cpfrExitRxLoad based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrExitRxLoad_Type.__name__ = "Gauge32"
_CpfrExitRxLoad_Object = MibTableColumn
cpfrExitRxLoad = _CpfrExitRxLoad_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 32),
    _CpfrExitRxLoad_Type()
)
cpfrExitRxLoad.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrExitRxLoad.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitRxLoad.setDescription("This object indicates the receive traffic load of the exit.")
_CpfrExitNickName_Type = SnmpAdminString
_CpfrExitNickName_Object = MibTableColumn
cpfrExitNickName = _CpfrExitNickName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 33),
    _CpfrExitNickName_Type()
)
cpfrExitNickName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrExitNickName.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitNickName.setDescription("The object indicates the exit nickname assigned to an external PfR interface.")


class _CpfrExitCost1_Type(Gauge32):
    """Custom type cpfrExitCost1 based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrExitCost1_Type.__name__ = "Gauge32"
_CpfrExitCost1_Object = MibTableColumn
cpfrExitCost1 = _CpfrExitCost1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 34),
    _CpfrExitCost1_Type()
)
cpfrExitCost1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrExitCost1.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitCost1.setUnits("dollars")
if mibBuilder.loadTexts:
    cpfrExitCost1.setDescription("This object indicates the exit link cost for the current month.")


class _CpfrExitSustainedUtil1_Type(Gauge32):
    """Custom type cpfrExitSustainedUtil1 based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrExitSustainedUtil1_Type.__name__ = "Gauge32"
_CpfrExitSustainedUtil1_Object = MibTableColumn
cpfrExitSustainedUtil1 = _CpfrExitSustainedUtil1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 35),
    _CpfrExitSustainedUtil1_Type()
)
cpfrExitSustainedUtil1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrExitSustainedUtil1.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitSustainedUtil1.setUnits("Kbps")
if mibBuilder.loadTexts:
    cpfrExitSustainedUtil1.setDescription("This object indicates the sustained utilization of the exit link in the current month.")


class _CpfrExitCost2_Type(Gauge32):
    """Custom type cpfrExitCost2 based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrExitCost2_Type.__name__ = "Gauge32"
_CpfrExitCost2_Object = MibTableColumn
cpfrExitCost2 = _CpfrExitCost2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 36),
    _CpfrExitCost2_Type()
)
cpfrExitCost2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrExitCost2.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitCost2.setUnits("dollars")
if mibBuilder.loadTexts:
    cpfrExitCost2.setDescription("This object indicates the exit link cost of the previous month.")


class _CpfrExitSustainedUtil2_Type(Gauge32):
    """Custom type cpfrExitSustainedUtil2 based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrExitSustainedUtil2_Type.__name__ = "Gauge32"
_CpfrExitSustainedUtil2_Object = MibTableColumn
cpfrExitSustainedUtil2 = _CpfrExitSustainedUtil2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 37),
    _CpfrExitSustainedUtil2_Type()
)
cpfrExitSustainedUtil2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrExitSustainedUtil2.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitSustainedUtil2.setUnits("Kbps")
if mibBuilder.loadTexts:
    cpfrExitSustainedUtil2.setDescription("This object indicates the sustained utilization of the exit link for the month prior to the previous month.")


class _CpfrExitCost3_Type(Gauge32):
    """Custom type cpfrExitCost3 based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrExitCost3_Type.__name__ = "Gauge32"
_CpfrExitCost3_Object = MibTableColumn
cpfrExitCost3 = _CpfrExitCost3_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 38),
    _CpfrExitCost3_Type()
)
cpfrExitCost3.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrExitCost3.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitCost3.setUnits("dollars")
if mibBuilder.loadTexts:
    cpfrExitCost3.setDescription("This object indicates the exit link cost for the month prior to the previous month.")


class _CpfrExitSustainedUtil3_Type(Gauge32):
    """Custom type cpfrExitSustainedUtil3 based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrExitSustainedUtil3_Type.__name__ = "Gauge32"
_CpfrExitSustainedUtil3_Object = MibTableColumn
cpfrExitSustainedUtil3 = _CpfrExitSustainedUtil3_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 39),
    _CpfrExitSustainedUtil3_Type()
)
cpfrExitSustainedUtil3.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrExitSustainedUtil3.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitSustainedUtil3.setUnits("Kbps")
if mibBuilder.loadTexts:
    cpfrExitSustainedUtil3.setDescription("This object indicates the sustained utilization of the exit link the month prior to the previous month.")


class _CpfrExitRollupTotal_Type(Gauge32):
    """Custom type cpfrExitRollupTotal based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrExitRollupTotal_Type.__name__ = "Gauge32"
_CpfrExitRollupTotal_Object = MibTableColumn
cpfrExitRollupTotal = _CpfrExitRollupTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 40),
    _CpfrExitRollupTotal_Type()
)
cpfrExitRollupTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrExitRollupTotal.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitRollupTotal.setUnits("minutes")
if mibBuilder.loadTexts:
    cpfrExitRollupTotal.setDescription("This object indicates the total rollups.")


class _CpfrExitRollupDiscard_Type(Gauge32):
    """Custom type cpfrExitRollupDiscard based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrExitRollupDiscard_Type.__name__ = "Gauge32"
_CpfrExitRollupDiscard_Object = MibTableColumn
cpfrExitRollupDiscard = _CpfrExitRollupDiscard_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 41),
    _CpfrExitRollupDiscard_Type()
)
cpfrExitRollupDiscard.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrExitRollupDiscard.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitRollupDiscard.setDescription("This object indicates the total discarded rollups.")


class _CpfrExitRollupLeft_Type(Gauge32):
    """Custom type cpfrExitRollupLeft based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrExitRollupLeft_Type.__name__ = "Gauge32"
_CpfrExitRollupLeft_Object = MibTableColumn
cpfrExitRollupLeft = _CpfrExitRollupLeft_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 42),
    _CpfrExitRollupLeft_Type()
)
cpfrExitRollupLeft.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrExitRollupLeft.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitRollupLeft.setDescription("This object indicates the left over rollups.")


class _CpfrExitRollupCollected_Type(Gauge32):
    """Custom type cpfrExitRollupCollected based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrExitRollupCollected_Type.__name__ = "Gauge32"
_CpfrExitRollupCollected_Object = MibTableColumn
cpfrExitRollupCollected = _CpfrExitRollupCollected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 43),
    _CpfrExitRollupCollected_Type()
)
cpfrExitRollupCollected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrExitRollupCollected.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitRollupCollected.setDescription("This object indicates the rollups that are being collected.")


class _CpfrExitRollupMomTgtUtil_Type(Gauge32):
    """Custom type cpfrExitRollupMomTgtUtil based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrExitRollupMomTgtUtil_Type.__name__ = "Gauge32"
_CpfrExitRollupMomTgtUtil_Object = MibTableColumn
cpfrExitRollupMomTgtUtil = _CpfrExitRollupMomTgtUtil_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 44),
    _CpfrExitRollupMomTgtUtil_Type()
)
cpfrExitRollupMomTgtUtil.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrExitRollupMomTgtUtil.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitRollupMomTgtUtil.setUnits("Kbps")
if mibBuilder.loadTexts:
    cpfrExitRollupMomTgtUtil.setDescription("This object indicates the momentary utilization of the targets.")


class _CpfrExitRollupStartingTgtUtil_Type(Gauge32):
    """Custom type cpfrExitRollupStartingTgtUtil based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrExitRollupStartingTgtUtil_Type.__name__ = "Gauge32"
_CpfrExitRollupStartingTgtUtil_Object = MibTableColumn
cpfrExitRollupStartingTgtUtil = _CpfrExitRollupStartingTgtUtil_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 45),
    _CpfrExitRollupStartingTgtUtil_Type()
)
cpfrExitRollupStartingTgtUtil.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrExitRollupStartingTgtUtil.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitRollupStartingTgtUtil.setUnits("Kbps")
if mibBuilder.loadTexts:
    cpfrExitRollupStartingTgtUtil.setDescription("This object indicates the target when the rollup starts.")


class _CpfrExitRollupCurrentTgtUtil_Type(Gauge32):
    """Custom type cpfrExitRollupCurrentTgtUtil based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrExitRollupCurrentTgtUtil_Type.__name__ = "Gauge32"
_CpfrExitRollupCurrentTgtUtil_Object = MibTableColumn
cpfrExitRollupCurrentTgtUtil = _CpfrExitRollupCurrentTgtUtil_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 46),
    _CpfrExitRollupCurrentTgtUtil_Type()
)
cpfrExitRollupCurrentTgtUtil.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrExitRollupCurrentTgtUtil.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitRollupCurrentTgtUtil.setUnits("kbps")
if mibBuilder.loadTexts:
    cpfrExitRollupCurrentTgtUtil.setDescription("This object indicates current rollup target.")
_CpfrExitRollupCumRxBytes_Type = Counter32
_CpfrExitRollupCumRxBytes_Object = MibTableColumn
cpfrExitRollupCumRxBytes = _CpfrExitRollupCumRxBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 47),
    _CpfrExitRollupCumRxBytes_Type()
)
cpfrExitRollupCumRxBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrExitRollupCumRxBytes.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitRollupCumRxBytes.setDescription("This object indicates the cumulative receive bytes in a rollup.")
_CpfrExitRollupCumTxBytes_Type = Counter32
_CpfrExitRollupCumTxBytes_Object = MibTableColumn
cpfrExitRollupCumTxBytes = _CpfrExitRollupCumTxBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 48),
    _CpfrExitRollupCumTxBytes_Type()
)
cpfrExitRollupCumTxBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrExitRollupCumTxBytes.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitRollupCumTxBytes.setDescription("This object indicates the cumulative transmit bytes in a rollup.")
_CpfrExitRollupTimeRemain_Type = TimeInterval
_CpfrExitRollupTimeRemain_Object = MibTableColumn
cpfrExitRollupTimeRemain = _CpfrExitRollupTimeRemain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 49),
    _CpfrExitRollupTimeRemain_Type()
)
cpfrExitRollupTimeRemain.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrExitRollupTimeRemain.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitRollupTimeRemain.setDescription("This object indicates the remaining time before a new rollup is started.")


class _CpfrExitOperStatus_Type(Integer32):
    """Custom type cpfrExitOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2))
    )


_CpfrExitOperStatus_Type.__name__ = "Integer32"
_CpfrExitOperStatus_Object = MibTableColumn
cpfrExitOperStatus = _CpfrExitOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 50),
    _CpfrExitOperStatus_Type()
)
cpfrExitOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrExitOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitOperStatus.setDescription("This object indicates the current status of an exit. 'up' The exit is up. 'down' The exit is down.")
_CpfrExitRsvpBandwidthPool_Type = CounterBasedGauge64
_CpfrExitRsvpBandwidthPool_Object = MibTableColumn
cpfrExitRsvpBandwidthPool = _CpfrExitRsvpBandwidthPool_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 9, 1, 51),
    _CpfrExitRsvpBandwidthPool_Type()
)
cpfrExitRsvpBandwidthPool.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrExitRsvpBandwidthPool.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitRsvpBandwidthPool.setUnits("bytes")
if mibBuilder.loadTexts:
    cpfrExitRsvpBandwidthPool.setDescription("This object indicates the bandwidth pool for RSVP in PfR.")
_CpfrExitCostTierTable_Object = MibTable
cpfrExitCostTierTable = _CpfrExitCostTierTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 10)
)
if mibBuilder.loadTexts:
    cpfrExitCostTierTable.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitCostTierTable.setDescription("This table lists the cost tier instances created by the system. This table has an expansion dependent relationship on the cpfrExitTable, containing zero or more rows for each cpfrExitEntry.")
_CpfrExitCostTierEntry_Object = MibTableRow
cpfrExitCostTierEntry = _CpfrExitCostTierEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 10, 1)
)
cpfrExitCostTierEntry.setIndexNames(
    (0, "CISCO-PFR-MIB", "cpfrMCIndex"),
    (0, "CISCO-PFR-MIB", "cpfrBRIndex"),
    (0, "CISCO-PFR-MIB", "cpfrExitIndex"),
    (0, "CISCO-PFR-MIB", "cpfrExitCostTierIndex"),
)
if mibBuilder.loadTexts:
    cpfrExitCostTierEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitCostTierEntry.setDescription("An entry describing the configuration of a cost tier of a PfR monitored or Controlled exit. A peer SNMP entity may create a cost tier for a PfR monitored or controlled exit by setting an instance of cpfrExitCostTierRowStatus to 'createAndWait' or 'createAndGo'. Observe that an implementation that does not support these option must specify these limitations in an agent capability statement. Other management entities (e.g., the local console) may create a cost tier for a PfR monitored or controlled external exit. In these cases, the system must automatically create a row in the cpfrExitCostTierTable. A peer SNMP entity may destroy a cost tier from a PfR monitored or controlled external exit by setting the corresponding instance of cpfrLinkGroupRowStatus to 'destroy'. Observe that an implementation that does not support this option must specify this limitation in an agent capability statement. Other management entities may destroy a cost tier from a PfR monitored or controlled external exit. In these cases, the system must automatically destroy the corresponding row in the cpfrExitCostTierTable. The system automatically destroys rows when the system or EMS/NMS destroys the corresponding entry in cpfrExitEntry.")


class _CpfrExitCostTierIndex_Type(Unsigned32):
    """Custom type cpfrExitCostTierIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrExitCostTierIndex_Type.__name__ = "Unsigned32"
_CpfrExitCostTierIndex_Object = MibTableColumn
cpfrExitCostTierIndex = _CpfrExitCostTierIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 10, 1, 1),
    _CpfrExitCostTierIndex_Type()
)
cpfrExitCostTierIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpfrExitCostTierIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitCostTierIndex.setDescription("This object indicates an arbitrary integer-value that uniquely identifies the cost tier of a PfR monitored/controlled exit.")


class _CpfrExitCostTierStorageType_Type(StorageType):
    """Custom type cpfrExitCostTierStorageType based on StorageType"""
    defaultValue = 3


_CpfrExitCostTierStorageType_Type.__name__ = "StorageType"
_CpfrExitCostTierStorageType_Object = MibTableColumn
cpfrExitCostTierStorageType = _CpfrExitCostTierStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 10, 1, 2),
    _CpfrExitCostTierStorageType_Type()
)
cpfrExitCostTierStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrExitCostTierStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitCostTierStorageType.setDescription("This object specifies the memory realization of the row. The following columnar objects are allowed to be writable when the storageType of this entry is permanent(4): cpfrExitCostTierFee.")
_CpfrExitCostTierRowStatus_Type = RowStatus
_CpfrExitCostTierRowStatus_Object = MibTableColumn
cpfrExitCostTierRowStatus = _CpfrExitCostTierRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 10, 1, 3),
    _CpfrExitCostTierRowStatus_Type()
)
cpfrExitCostTierRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrExitCostTierRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitCostTierRowStatus.setDescription("This object specifies the status of a row in the exit cost tier table. The following columnar objects must be valid in order to transition the row to the active state: cpfrExitCostTierFee. The following columnar objects can be modified when the row is in the active state: None")


class _CpfrExitCostTierFee_Type(Unsigned32):
    """Custom type cpfrExitCostTierFee based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrExitCostTierFee_Type.__name__ = "Unsigned32"
_CpfrExitCostTierFee_Object = MibTableColumn
cpfrExitCostTierFee = _CpfrExitCostTierFee_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 10, 1, 4),
    _CpfrExitCostTierFee_Type()
)
cpfrExitCostTierFee.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrExitCostTierFee.setStatus("current")
if mibBuilder.loadTexts:
    cpfrExitCostTierFee.setDescription("This object specifies the cost value of a cost tier.")
_CpfrTrafficClassTable_Object = MibTable
cpfrTrafficClassTable = _CpfrTrafficClassTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 11)
)
if mibBuilder.loadTexts:
    cpfrTrafficClassTable.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTrafficClassTable.setDescription("This table lists the TC instances created by the system.")
_CpfrTrafficClassEntry_Object = MibTableRow
cpfrTrafficClassEntry = _CpfrTrafficClassEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 11, 1)
)
cpfrTrafficClassEntry.setIndexNames(
    (0, "CISCO-PFR-MIB", "cpfrMCIndex"),
    (0, "CISCO-PFR-MIB", "cpfrTrafficClassIndex"),
)
if mibBuilder.loadTexts:
    cpfrTrafficClassEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTrafficClassEntry.setDescription("An entry describing the metrics that identify a PfR monitored or controlled TC. A device supporting PfR creates a row in a cpfrTrafficClassTable when it recognizes the addition of a new TC monitored by PfR. Likewise, such a device destroys a row in the cpfrTrafficClassTable when a TC has been purged from the system.")


class _CpfrTrafficClassIndex_Type(Unsigned32):
    """Custom type cpfrTrafficClassIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CpfrTrafficClassIndex_Type.__name__ = "Unsigned32"
_CpfrTrafficClassIndex_Object = MibTableColumn
cpfrTrafficClassIndex = _CpfrTrafficClassIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 11, 1, 1),
    _CpfrTrafficClassIndex_Type()
)
cpfrTrafficClassIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpfrTrafficClassIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTrafficClassIndex.setDescription("This object indicates an arbitrary integer-value that uniquely identifies a TC monitored/controlled by PfR.")


class _CpfrTCBRIndex_Type(PfrBorderRouterIndex):
    """Custom type cpfrTCBRIndex based on PfrBorderRouterIndex"""
    subtypeSpec = PfrBorderRouterIndex.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CpfrTCBRIndex_Type.__name__ = "PfrBorderRouterIndex"
_CpfrTCBRIndex_Object = MibTableColumn
cpfrTCBRIndex = _CpfrTCBRIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 11, 1, 2),
    _CpfrTCBRIndex_Type()
)
cpfrTCBRIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCBRIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCBRIndex.setDescription("This object indicates the index of the BR on which PfR is controlling the TC.")
_CpfrTCBRExitIndex_Type = PfrExitIndex
_CpfrTCBRExitIndex_Object = MibTableColumn
cpfrTCBRExitIndex = _CpfrTCBRExitIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 11, 1, 3),
    _CpfrTCBRExitIndex_Type()
)
cpfrTCBRExitIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCBRExitIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCBRExitIndex.setDescription("This object indicates the index of the exit on which PfR is controlling the TC.")
_CpfrTCMapIndex_Type = PfrMapIndexOrZero
_CpfrTCMapIndex_Object = MibTableColumn
cpfrTCMapIndex = _CpfrTCMapIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 11, 1, 4),
    _CpfrTCMapIndex_Type()
)
cpfrTCMapIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCMapIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCMapIndex.setDescription("This object indicates the map index of the PfR map defining the policy for the TC.")
_CpfrTCMapPolicyIndex_Type = PfrMapPolicyIndex
_CpfrTCMapPolicyIndex_Object = MibTableColumn
cpfrTCMapPolicyIndex = _CpfrTCMapPolicyIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 11, 1, 5),
    _CpfrTCMapPolicyIndex_Type()
)
cpfrTCMapPolicyIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCMapPolicyIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCMapPolicyIndex.setDescription("This object indicates the map policy index of the PfR map defining the policy for the TC.")


class _CpfrTrafficClassValid_Type(Bits):
    """Custom type cpfrTrafficClassValid based on Bits"""
    namedValues = NamedValues(
        *(("source", 0),
          ("destination", 1),
          ("sourcePort", 2),
          ("destinationPort", 3),
          ("dscp", 4),
          ("protocol", 5),
          ("nbar", 6))
    )

_CpfrTrafficClassValid_Type.__name__ = "Bits"
_CpfrTrafficClassValid_Object = MibTableColumn
cpfrTrafficClassValid = _CpfrTrafficClassValid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 11, 1, 6),
    _CpfrTrafficClassValid_Type()
)
cpfrTrafficClassValid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTrafficClassValid.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTrafficClassValid.setDescription("This object indicates which objects in the traffic class table are valid. If an attribute of a TC is configured, the corresponding bit in this object should be set. 'source' Source address is valid. 'destination' Destination address is valid. 'sourcePort' Source port object in the entry is valid. 'destinationPort' Destination port object in the entry is valid. 'dscp' DSCP object in the entry is valid. 'protocol' Protocol object in the entry is valid. 'nbar' NBAR object in the entry is valid.")
_CpfrTCSrcPrefixType_Type = InetAddressType
_CpfrTCSrcPrefixType_Object = MibTableColumn
cpfrTCSrcPrefixType = _CpfrTCSrcPrefixType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 11, 1, 7),
    _CpfrTCSrcPrefixType_Type()
)
cpfrTCSrcPrefixType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCSrcPrefixType.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCSrcPrefixType.setDescription("This object indicates the type of IP address indicated by the corresponding instance of cpfrTCSrcPrefix.")
_CpfrTCSrcPrefix_Type = InetAddress
_CpfrTCSrcPrefix_Object = MibTableColumn
cpfrTCSrcPrefix = _CpfrTCSrcPrefix_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 11, 1, 8),
    _CpfrTCSrcPrefix_Type()
)
cpfrTCSrcPrefix.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCSrcPrefix.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCSrcPrefix.setDescription("This object indicates the source IP prefix of the corresponding TC.")


class _CpfrTCSrcPrefixLen_Type(Gauge32):
    """Custom type cpfrTCSrcPrefixLen based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrTCSrcPrefixLen_Type.__name__ = "Gauge32"
_CpfrTCSrcPrefixLen_Object = MibTableColumn
cpfrTCSrcPrefixLen = _CpfrTCSrcPrefixLen_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 11, 1, 9),
    _CpfrTCSrcPrefixLen_Type()
)
cpfrTCSrcPrefixLen.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCSrcPrefixLen.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCSrcPrefixLen.setDescription("This object indicates the prefix length of source IP address for the TC.")
_CpfrTCSrcMinPort_Type = CiscoPort
_CpfrTCSrcMinPort_Object = MibTableColumn
cpfrTCSrcMinPort = _CpfrTCSrcMinPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 11, 1, 10),
    _CpfrTCSrcMinPort_Type()
)
cpfrTCSrcMinPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCSrcMinPort.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCSrcMinPort.setDescription("This object indicates the minimum source port number for a TC.")
_CpfrTCSrcMaxPort_Type = CiscoPort
_CpfrTCSrcMaxPort_Object = MibTableColumn
cpfrTCSrcMaxPort = _CpfrTCSrcMaxPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 11, 1, 11),
    _CpfrTCSrcMaxPort_Type()
)
cpfrTCSrcMaxPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCSrcMaxPort.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCSrcMaxPort.setDescription("This object indicates the maximum source port number for a TC")
_CpfrTCDstPrefixType_Type = InetAddressType
_CpfrTCDstPrefixType_Object = MibTableColumn
cpfrTCDstPrefixType = _CpfrTCDstPrefixType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 11, 1, 12),
    _CpfrTCDstPrefixType_Type()
)
cpfrTCDstPrefixType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCDstPrefixType.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCDstPrefixType.setDescription("This object indicates the type of IP address indicated by the corresponding instances of cpfrTCDstPrefix.")
_CpfrTCDstPrefix_Type = InetAddress
_CpfrTCDstPrefix_Object = MibTableColumn
cpfrTCDstPrefix = _CpfrTCDstPrefix_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 11, 1, 13),
    _CpfrTCDstPrefix_Type()
)
cpfrTCDstPrefix.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCDstPrefix.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCDstPrefix.setDescription("This object indicates the destination IP prefix of the corresponding TC.")


class _CpfrTCDstPrefixLen_Type(Gauge32):
    """Custom type cpfrTCDstPrefixLen based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrTCDstPrefixLen_Type.__name__ = "Gauge32"
_CpfrTCDstPrefixLen_Object = MibTableColumn
cpfrTCDstPrefixLen = _CpfrTCDstPrefixLen_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 11, 1, 14),
    _CpfrTCDstPrefixLen_Type()
)
cpfrTCDstPrefixLen.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCDstPrefixLen.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCDstPrefixLen.setDescription("This object indicates the prefix length of destination IP address for the TC.")
_CpfrTCDstMinPort_Type = CiscoPort
_CpfrTCDstMinPort_Object = MibTableColumn
cpfrTCDstMinPort = _CpfrTCDstMinPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 11, 1, 15),
    _CpfrTCDstMinPort_Type()
)
cpfrTCDstMinPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCDstMinPort.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCDstMinPort.setDescription("This object indicates the minimum destination port of a TC.")
_CpfrTCDstMaxPort_Type = CiscoPort
_CpfrTCDstMaxPort_Object = MibTableColumn
cpfrTCDstMaxPort = _CpfrTCDstMaxPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 11, 1, 16),
    _CpfrTCDstMaxPort_Type()
)
cpfrTCDstMaxPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCDstMaxPort.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCDstMaxPort.setDescription("This object indicates the maximum destination port of a TC")


class _CpfrTCDscpValue_Type(DscpOrAny):
    """Custom type cpfrTCDscpValue based on DscpOrAny"""
    subtypeSpec = DscpOrAny.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, -1),
        ValueRangeConstraint(0, 63),
    )


_CpfrTCDscpValue_Type.__name__ = "DscpOrAny"
_CpfrTCDscpValue_Object = MibTableColumn
cpfrTCDscpValue = _CpfrTCDscpValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 11, 1, 17),
    _CpfrTCDscpValue_Type()
)
cpfrTCDscpValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCDscpValue.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCDscpValue.setDescription("This object indicates the Differentiated Services Code Point (DSCP) value of a TC.")


class _CpfrTCProtocol_Type(Integer32):
    """Custom type cpfrTCProtocol based on Integer32"""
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
        *(("static", 1),
          ("eigrp", 2),
          ("ribpbr", 3),
          ("bgp", 4),
          ("pbr", 5),
          ("cce", 6),
          ("unknown", 7))
    )


_CpfrTCProtocol_Type.__name__ = "Integer32"
_CpfrTCProtocol_Object = MibTableColumn
cpfrTCProtocol = _CpfrTCProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 11, 1, 18),
    _CpfrTCProtocol_Type()
)
cpfrTCProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCProtocol.setUnits("bgp")
if mibBuilder.loadTexts:
    cpfrTCProtocol.setDescription("This object indicates the routing protocol by a TC.")
_CpfrTCNbarApplication_Type = CiscoPdProtocolIndex
_CpfrTCNbarApplication_Object = MibTableColumn
cpfrTCNbarApplication = _CpfrTCNbarApplication_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 11, 1, 19),
    _CpfrTCNbarApplication_Type()
)
cpfrTCNbarApplication.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCNbarApplication.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCNbarApplication.setDescription("This object indicates the application or protocol recognized by NBAR. The value of this object points to an entry in cnpdSupportedProtocolsTable, which describes the recognized protocol, and is defined in CISCO-NBAR-PROTOCOL-DISCOVERY-MIB.")
_CpfrTrafficClassStatusTable_Object = MibTable
cpfrTrafficClassStatusTable = _CpfrTrafficClassStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 12)
)
if mibBuilder.loadTexts:
    cpfrTrafficClassStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTrafficClassStatusTable.setDescription("This table lists the TC status instances created by the system. This table has an one-to-one relationship with cpfrTrafficClassTable, containing a row for each entry in cpfrTrafficClassTable.")
_CpfrTrafficClassStatusEntry_Object = MibTableRow
cpfrTrafficClassStatusEntry = _CpfrTrafficClassStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 12, 1)
)
cpfrTrafficClassStatusEntry.setIndexNames(
    (0, "CISCO-PFR-MIB", "cpfrMCIndex"),
    (0, "CISCO-PFR-MIB", "cpfrTrafficClassIndex"),
)
if mibBuilder.loadTexts:
    cpfrTrafficClassStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTrafficClassStatusEntry.setDescription("An entry describing the status of a PfR monitored or controlled TC. A device supporting PfR creates a row in a cpfrTrafficClassStatusTable when it recognizes the addition of a new TC. Likewise, such a device destroys a row in the cpfrTrafficClassStatusTable when a TC has been purged from the system.")


class _CpfrTCStatus_Type(Integer32):
    """Custom type cpfrTCStatus based on Integer32"""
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
        *(("default", 1),
          ("choose", 2),
          ("holddown", 3),
          ("inpolicy", 4),
          ("oopolicy", 5))
    )


_CpfrTCStatus_Type.__name__ = "Integer32"
_CpfrTCStatus_Object = MibTableColumn
cpfrTCStatus = _CpfrTCStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 12, 1, 1),
    _CpfrTCStatus_Type()
)
cpfrTCStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCStatus.setDescription("This object indicates the current state of a TC. 'default' The state means that the parent IP routes control the exit for this destination prefix. This would be the same behavior as if PfR were not configured or was shutdown. 'choose' The state indicates PfR is choosing the exit for the prefix. 'holddown' The state is seen when a TC is initially controlled by PfR. This holddown concept is applied to prevent churning or erratic behavior of PfR managed routes from being injected and withdrawn from the IP routing table (and subsequently being redistributed by some IGP) or BGP tables. 'inpolicy' This state means that the prefix meets the policy associated with this prefix or application. 'oopolicy' The prefix or application has been identified as failing to meet its respective policy.")


class _CpfrTCSType_Type(Integer32):
    """Custom type cpfrTCSType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("learned", 1),
          ("configured", 2))
    )


_CpfrTCSType_Type.__name__ = "Integer32"
_CpfrTCSType_Object = MibTableColumn
cpfrTCSType = _CpfrTCSType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 12, 1, 2),
    _CpfrTCSType_Type()
)
cpfrTCSType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCSType.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCSType.setDescription("This object indicates whether a TC was learned or configured. 'learned' The TC is learned by PfR. 'configured' The TC is configured via CLI command.")
_CpfrTCSLearnListIndex_Type = PfrLearnListIndexOrZero
_CpfrTCSLearnListIndex_Object = MibTableColumn
cpfrTCSLearnListIndex = _CpfrTCSLearnListIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 12, 1, 3),
    _CpfrTCSLearnListIndex_Type()
)
cpfrTCSLearnListIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCSLearnListIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCSLearnListIndex.setDescription("This object indicates the index of the learn list responsible for PfR learning this TC.")


class _CpfrTCSTimeOnCurrExit_Type(Gauge32):
    """Custom type cpfrTCSTimeOnCurrExit based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrTCSTimeOnCurrExit_Type.__name__ = "Gauge32"
_CpfrTCSTimeOnCurrExit_Object = MibTableColumn
cpfrTCSTimeOnCurrExit = _CpfrTCSTimeOnCurrExit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 12, 1, 4),
    _CpfrTCSTimeOnCurrExit_Type()
)
cpfrTCSTimeOnCurrExit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCSTimeOnCurrExit.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCSTimeOnCurrExit.setUnits("seconds")
if mibBuilder.loadTexts:
    cpfrTCSTimeOnCurrExit.setDescription("This object indicates the length of time the TC has been controlled on the current exit.")


class _CpfrTCSControlState_Type(Integer32):
    """Custom type cpfrTCSControlState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("controlled", 1),
          ("uncontrolled", 2))
    )


_CpfrTCSControlState_Type.__name__ = "Integer32"
_CpfrTCSControlState_Object = MibTableColumn
cpfrTCSControlState = _CpfrTCSControlState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 12, 1, 5),
    _CpfrTCSControlState_Type()
)
cpfrTCSControlState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCSControlState.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCSControlState.setDescription("The object indicates the control state of a TC. 'controlled' PfR is controlling this TC. 'uncontrolled' PfR is not controlling this TC.")


class _CpfrTCSControlBy_Type(Integer32):
    """Custom type cpfrTCSControlBy based on Integer32"""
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
        *(("static", 1),
          ("eigrp", 2),
          ("ribpbr", 3),
          ("bgp", 4),
          ("pbr", 5),
          ("cce", 6),
          ("unknown", 7))
    )


_CpfrTCSControlBy_Type.__name__ = "Integer32"
_CpfrTCSControlBy_Object = MibTableColumn
cpfrTCSControlBy = _CpfrTCSControlBy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 12, 1, 6),
    _CpfrTCSControlBy_Type()
)
cpfrTCSControlBy.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCSControlBy.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCSControlBy.setDescription("This object indicates which routing protocol a TC is being controlled by. 'static' TC is controlled by static routing protocol. 'eigrp' TC is controlled by EIGRP. 'ribpbr' TC is controlled by RIB. 'bgp' TC is controlled by BGP 'pbr' TC is controlled by PBR. 'cce' TC is controlled by CCE. 'unknown' TC os controlled by unknown protocols")


class _CpfrTCSTimeRemainCurrState_Type(Gauge32):
    """Custom type cpfrTCSTimeRemainCurrState based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrTCSTimeRemainCurrState_Type.__name__ = "Gauge32"
_CpfrTCSTimeRemainCurrState_Object = MibTableColumn
cpfrTCSTimeRemainCurrState = _CpfrTCSTimeRemainCurrState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 12, 1, 7),
    _CpfrTCSTimeRemainCurrState_Type()
)
cpfrTCSTimeRemainCurrState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCSTimeRemainCurrState.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCSTimeRemainCurrState.setUnits("seconds")
if mibBuilder.loadTexts:
    cpfrTCSTimeRemainCurrState.setDescription("This object indicates the time remaining before the prefix timer expires.")
_CpfrTCSLastOOPEventTime_Type = TimeStamp
_CpfrTCSLastOOPEventTime_Object = MibTableColumn
cpfrTCSLastOOPEventTime = _CpfrTCSLastOOPEventTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 12, 1, 8),
    _CpfrTCSLastOOPEventTime_Type()
)
cpfrTCSLastOOPEventTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCSLastOOPEventTime.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCSLastOOPEventTime.setDescription("This object indicates the time when the last out-of-policy event was observed.")


class _CpfrTCSLastOOPReason_Type(Integer32):
    """Custom type cpfrTCSLastOOPReason based on Integer32"""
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
        *(("delayOOPPassiveMode", 1),
          ("lossOOPPassiveMode", 2),
          ("unreachableOOPPassiveMode", 3),
          ("delayOOPActiveMode", 4),
          ("lossOOPActiveMode", 5),
          ("unreachableOOPActiveMode", 6),
          ("jitterOOPActiveMode", 7),
          ("mosOOPActiveMode", 8),
          ("none", 9),
          ("rsvpOOPRecomputeExclude", 10))
    )


_CpfrTCSLastOOPReason_Type.__name__ = "Integer32"
_CpfrTCSLastOOPReason_Object = MibTableColumn
cpfrTCSLastOOPReason = _CpfrTCSLastOOPReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 12, 1, 9),
    _CpfrTCSLastOOPReason_Type()
)
cpfrTCSLastOOPReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCSLastOOPReason.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCSLastOOPReason.setDescription("This object indicates the last out-of-policy reason. This object indicates the reason that causes an out-of-policy event. 'delayOOPassiveMode' The Delay is out of policy in passive mode. 'lossOOPassiveMode' The loss is out of policy in passive mode. 'unreachableOOPassiveMode' The unreachability rate is out of policy in passive mode. 'delayOOPActiveMode' The Delay is out of policy in active mode. 'lossOOPActiveMode' The loss is out of policy in active mode. 'unreachableOOPActiveMode' The unreachability rate is out of policy in active mode. 'jitterOOPActiveMode' The jitter is out of policy in active mode. 'mosOOPActiveMode' The mos is out of policy in active mode. 'none' no reason. 'rsvpRecomputeExclude' The TC was excluded by recomputing RSVP bandwidth.")
_CpfrTCSLastRouteChangeEvent_Type = TimeStamp
_CpfrTCSLastRouteChangeEvent_Object = MibTableColumn
cpfrTCSLastRouteChangeEvent = _CpfrTCSLastRouteChangeEvent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 12, 1, 10),
    _CpfrTCSLastRouteChangeEvent_Type()
)
cpfrTCSLastRouteChangeEvent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCSLastRouteChangeEvent.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCSLastRouteChangeEvent.setDescription("This object indicates the value of sysUpTime when the last route change occurred for this TC.")
_CpfrTCSLastRouteChangeReason_Type = PfrLastUncontrolReason
_CpfrTCSLastRouteChangeReason_Object = MibTableColumn
cpfrTCSLastRouteChangeReason = _CpfrTCSLastRouteChangeReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 12, 1, 11),
    _CpfrTCSLastRouteChangeReason_Type()
)
cpfrTCSLastRouteChangeReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCSLastRouteChangeReason.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCSLastRouteChangeReason.setDescription("This object indicates the reason the last route change occurred.")
_CpfrTrafficClassMetricTable_Object = MibTable
cpfrTrafficClassMetricTable = _CpfrTrafficClassMetricTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 13)
)
if mibBuilder.loadTexts:
    cpfrTrafficClassMetricTable.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTrafficClassMetricTable.setDescription("This table lists the TC's metrics instances created by the system. This table has an one-to-one relationship with cpfrTrafficClassTable, containing a row for each entry in cpfrTrafficClassTable.")
_CpfrTrafficClassMetricEntry_Object = MibTableRow
cpfrTrafficClassMetricEntry = _CpfrTrafficClassMetricEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 13, 1)
)
cpfrTrafficClassMetricEntry.setIndexNames(
    (0, "CISCO-PFR-MIB", "cpfrMCIndex"),
    (0, "CISCO-PFR-MIB", "cpfrTrafficClassIndex"),
)
if mibBuilder.loadTexts:
    cpfrTrafficClassMetricEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTrafficClassMetricEntry.setDescription("An entry describing the metric for a PfR monitored or controlled TC. A device supporting PfR creates a row in a cpfrTrafficClassMetricTable when it recognizes the addition of a new TC. Likewise, such a device destroys a row in the cpfrTrafficClassMetricTable when a TC has been purged from the system.")
_CpfrTCMLastUpdateTime_Type = TimeStamp
_CpfrTCMLastUpdateTime_Object = MibTableColumn
cpfrTCMLastUpdateTime = _CpfrTCMLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 13, 1, 1),
    _CpfrTCMLastUpdateTime_Type()
)
cpfrTCMLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCMLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCMLastUpdateTime.setDescription("This object indicates the value of sysUpTime when the metrics were last updated.")


class _CpfrTCMAge_Type(Gauge32):
    """Custom type cpfrTCMAge based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrTCMAge_Type.__name__ = "Gauge32"
_CpfrTCMAge_Object = MibTableColumn
cpfrTCMAge = _CpfrTCMAge_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 13, 1, 2),
    _CpfrTCMAge_Type()
)
cpfrTCMAge.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCMAge.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCMAge.setUnits("seconds")
if mibBuilder.loadTexts:
    cpfrTCMAge.setDescription("This object indicates the age of a metric.")


class _CpfrTCMetricsValid_Type(Bits):
    """Custom type cpfrTCMetricsValid based on Bits"""
    namedValues = NamedValues(
        *(("activeSTJitterAvg", 0),
          ("mosPercentage", 1),
          ("attempts", 2),
          ("packets", 3),
          ("passiveSTUnreachableAvg", 4),
          ("passiveSTdelayAvg", 5),
          ("passiveSTLossAvg", 6),
          ("activeSTUnreachableAvg", 7),
          ("activeSTDelayAvg", 8),
          ("passiveLTUnreachableAvg", 9),
          ("passiveLTDelayAvg", 10),
          ("passiveLTLossAvg", 11),
          ("activeLTUnreachableAvg", 12),
          ("activeLTDelayAvg", 13))
    )

_CpfrTCMetricsValid_Type.__name__ = "Bits"
_CpfrTCMetricsValid_Object = MibTableColumn
cpfrTCMetricsValid = _CpfrTCMetricsValid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 13, 1, 3),
    _CpfrTCMetricsValid_Type()
)
cpfrTCMetricsValid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCMetricsValid.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCMetricsValid.setDescription("This object indicates if an object in the entry is valid. 'relativeDelay' Relative delay is a valid value. 'relativeJitter' Relative jitter is a valid value. 'relativeDelayLoss' Relative loss is a valid value. 'relativeDelayUnreachable' Relative unreachability rate is a valid value. 'activeDelay' Absolute delay is a valid value. 'activeJitter' Absolute jitter is a valid value. 'activeLoss' Absolute loss is a valid value. 'activeUnreachable' Absolute unreachable rate is a valid value. 'mosPercentage' Most percentage is a valid value. 'attempts' The number of attempts is a valid value. 'packets' Probe packet is a valid value. 'passiveSTUnreachableAvg' Short time unreachability rate in passive mode is a valid value. 'passiveSTDelayAvg' Short time delay in passive mode is a valid value. 'passiveSTLossAvg' Short time loss in passive mode is a valid value. 'activeSTUnreachableAvg' Short time unreachability rate in active mode is a valid value. 'activeSTDelayAvg' Short time delay in active mode is a valid value. 'passiveLTUnreachableAvg' Long time unreachability rate in passive mode is a valid value. 'passiveLTDelayAvg' Long time delay in passive mode is a valid value. 'passiveLTLossAvg' Long time loss in passive mode is a valid value. 'activeLTUnreachableAvg' Long time unreachability rate in active mode is a valid value. 'activeLTDelayAvg' Long time delay in active mode is a valid value.")


class _CpfrTCMActiveSTJitterAvg_Type(Gauge32):
    """Custom type cpfrTCMActiveSTJitterAvg based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrTCMActiveSTJitterAvg_Type.__name__ = "Gauge32"
_CpfrTCMActiveSTJitterAvg_Object = MibTableColumn
cpfrTCMActiveSTJitterAvg = _CpfrTCMActiveSTJitterAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 13, 1, 4),
    _CpfrTCMActiveSTJitterAvg_Type()
)
cpfrTCMActiveSTJitterAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCMActiveSTJitterAvg.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCMActiveSTJitterAvg.setUnits("percent")
if mibBuilder.loadTexts:
    cpfrTCMActiveSTJitterAvg.setDescription("This object indicates average jitter of a TC in active mode.")


class _CpfrTCMMOSPercentage_Type(Gauge32):
    """Custom type cpfrTCMMOSPercentage based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CpfrTCMMOSPercentage_Type.__name__ = "Gauge32"
_CpfrTCMMOSPercentage_Object = MibTableColumn
cpfrTCMMOSPercentage = _CpfrTCMMOSPercentage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 13, 1, 5),
    _CpfrTCMMOSPercentage_Type()
)
cpfrTCMMOSPercentage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCMMOSPercentage.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCMMOSPercentage.setUnits("percent")
if mibBuilder.loadTexts:
    cpfrTCMMOSPercentage.setDescription("This object indicates the number of Mean Opinion Score (MOS) packets with a percentage below threshold in active mode.")


class _CpfrTCMAttempts_Type(Gauge32):
    """Custom type cpfrTCMAttempts based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrTCMAttempts_Type.__name__ = "Gauge32"
_CpfrTCMAttempts_Object = MibTableColumn
cpfrTCMAttempts = _CpfrTCMAttempts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 13, 1, 6),
    _CpfrTCMAttempts_Type()
)
cpfrTCMAttempts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCMAttempts.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCMAttempts.setUnits("attempts")
if mibBuilder.loadTexts:
    cpfrTCMAttempts.setDescription("This object indicates the number of attempts to send an active probe to a target for this TC.")


class _CpfrTCMPackets_Type(Gauge32):
    """Custom type cpfrTCMPackets based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrTCMPackets_Type.__name__ = "Gauge32"
_CpfrTCMPackets_Object = MibTableColumn
cpfrTCMPackets = _CpfrTCMPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 13, 1, 7),
    _CpfrTCMPackets_Type()
)
cpfrTCMPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCMPackets.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCMPackets.setUnits("Packets/probe")
if mibBuilder.loadTexts:
    cpfrTCMPackets.setDescription("This object indicates the number packets per jitter probe.")


class _CpfrTCMPassiveSTUnreachableAvg_Type(Gauge32):
    """Custom type cpfrTCMPassiveSTUnreachableAvg based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrTCMPassiveSTUnreachableAvg_Type.__name__ = "Gauge32"
_CpfrTCMPassiveSTUnreachableAvg_Object = MibTableColumn
cpfrTCMPassiveSTUnreachableAvg = _CpfrTCMPassiveSTUnreachableAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 13, 1, 8),
    _CpfrTCMPassiveSTUnreachableAvg_Type()
)
cpfrTCMPassiveSTUnreachableAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCMPassiveSTUnreachableAvg.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCMPassiveSTUnreachableAvg.setUnits("flows-per-million")
if mibBuilder.loadTexts:
    cpfrTCMPassiveSTUnreachableAvg.setDescription("This object indicates the number of the average short term unreachable targets in passive mode.")


class _CpfrTCMPassiveSTDelayAvg_Type(Gauge32):
    """Custom type cpfrTCMPassiveSTDelayAvg based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrTCMPassiveSTDelayAvg_Type.__name__ = "Gauge32"
_CpfrTCMPassiveSTDelayAvg_Object = MibTableColumn
cpfrTCMPassiveSTDelayAvg = _CpfrTCMPassiveSTDelayAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 13, 1, 9),
    _CpfrTCMPassiveSTDelayAvg_Type()
)
cpfrTCMPassiveSTDelayAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCMPassiveSTDelayAvg.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCMPassiveSTDelayAvg.setDescription("This object indicates the short term delay as measured by Netflow. The short term interval is 5 minutes.")


class _CpfrTCMPassiveSTLossAvg_Type(Gauge32):
    """Custom type cpfrTCMPassiveSTLossAvg based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrTCMPassiveSTLossAvg_Type.__name__ = "Gauge32"
_CpfrTCMPassiveSTLossAvg_Object = MibTableColumn
cpfrTCMPassiveSTLossAvg = _CpfrTCMPassiveSTLossAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 13, 1, 10),
    _CpfrTCMPassiveSTLossAvg_Type()
)
cpfrTCMPassiveSTLossAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCMPassiveSTLossAvg.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCMPassiveSTLossAvg.setUnits("packets")
if mibBuilder.loadTexts:
    cpfrTCMPassiveSTLossAvg.setDescription("This object indicates the number of short term packets lost in passive mode.")


class _CpfrTCMActiveSTUnreachableAvg_Type(Gauge32):
    """Custom type cpfrTCMActiveSTUnreachableAvg based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrTCMActiveSTUnreachableAvg_Type.__name__ = "Gauge32"
_CpfrTCMActiveSTUnreachableAvg_Object = MibTableColumn
cpfrTCMActiveSTUnreachableAvg = _CpfrTCMActiveSTUnreachableAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 13, 1, 11),
    _CpfrTCMActiveSTUnreachableAvg_Type()
)
cpfrTCMActiveSTUnreachableAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCMActiveSTUnreachableAvg.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCMActiveSTUnreachableAvg.setUnits("flows-per-million")
if mibBuilder.loadTexts:
    cpfrTCMActiveSTUnreachableAvg.setDescription("This object indicates the number of short term unreachable packets in active mode.")


class _CpfrTCMActiveSTDelayAvg_Type(Gauge32):
    """Custom type cpfrTCMActiveSTDelayAvg based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrTCMActiveSTDelayAvg_Type.__name__ = "Gauge32"
_CpfrTCMActiveSTDelayAvg_Object = MibTableColumn
cpfrTCMActiveSTDelayAvg = _CpfrTCMActiveSTDelayAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 13, 1, 12),
    _CpfrTCMActiveSTDelayAvg_Type()
)
cpfrTCMActiveSTDelayAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCMActiveSTDelayAvg.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCMActiveSTDelayAvg.setDescription("This object indicates the short term delay in milliseconds in active mode.")


class _CpfrTCMPassiveLTUnreachableAvg_Type(Gauge32):
    """Custom type cpfrTCMPassiveLTUnreachableAvg based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrTCMPassiveLTUnreachableAvg_Type.__name__ = "Gauge32"
_CpfrTCMPassiveLTUnreachableAvg_Object = MibTableColumn
cpfrTCMPassiveLTUnreachableAvg = _CpfrTCMPassiveLTUnreachableAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 13, 1, 13),
    _CpfrTCMPassiveLTUnreachableAvg_Type()
)
cpfrTCMPassiveLTUnreachableAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCMPassiveLTUnreachableAvg.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCMPassiveLTUnreachableAvg.setDescription("This object indicates the number of long term unreachable packets in flows-per-million in passive mode.")


class _CpfrTCMPassiveLTDelayAvg_Type(Gauge32):
    """Custom type cpfrTCMPassiveLTDelayAvg based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrTCMPassiveLTDelayAvg_Type.__name__ = "Gauge32"
_CpfrTCMPassiveLTDelayAvg_Object = MibTableColumn
cpfrTCMPassiveLTDelayAvg = _CpfrTCMPassiveLTDelayAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 13, 1, 14),
    _CpfrTCMPassiveLTDelayAvg_Type()
)
cpfrTCMPassiveLTDelayAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCMPassiveLTDelayAvg.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCMPassiveLTDelayAvg.setDescription("This object indicates the long term delay in milliseconds in passive mode.")


class _CpfrTCMPassiveLTLossAvg_Type(Gauge32):
    """Custom type cpfrTCMPassiveLTLossAvg based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrTCMPassiveLTLossAvg_Type.__name__ = "Gauge32"
_CpfrTCMPassiveLTLossAvg_Object = MibTableColumn
cpfrTCMPassiveLTLossAvg = _CpfrTCMPassiveLTLossAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 13, 1, 15),
    _CpfrTCMPassiveLTLossAvg_Type()
)
cpfrTCMPassiveLTLossAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCMPassiveLTLossAvg.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCMPassiveLTLossAvg.setDescription("This object indicates the number of packets lost over the long term in packets-per-million in passive mode.")


class _CpfrTCMActiveLTUnreachableAvg_Type(Gauge32):
    """Custom type cpfrTCMActiveLTUnreachableAvg based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrTCMActiveLTUnreachableAvg_Type.__name__ = "Gauge32"
_CpfrTCMActiveLTUnreachableAvg_Object = MibTableColumn
cpfrTCMActiveLTUnreachableAvg = _CpfrTCMActiveLTUnreachableAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 13, 1, 16),
    _CpfrTCMActiveLTUnreachableAvg_Type()
)
cpfrTCMActiveLTUnreachableAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCMActiveLTUnreachableAvg.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCMActiveLTUnreachableAvg.setDescription("This object indicates the number of long term unreachable packets in flows-per-million in active mode.")


class _CpfrTCMActiveLTDelayAvg_Type(Gauge32):
    """Custom type cpfrTCMActiveLTDelayAvg based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpfrTCMActiveLTDelayAvg_Type.__name__ = "Gauge32"
_CpfrTCMActiveLTDelayAvg_Object = MibTableColumn
cpfrTCMActiveLTDelayAvg = _CpfrTCMActiveLTDelayAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 13, 1, 17),
    _CpfrTCMActiveLTDelayAvg_Type()
)
cpfrTCMActiveLTDelayAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrTCMActiveLTDelayAvg.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTCMActiveLTDelayAvg.setDescription("This object indicates the long term delay in milliseconds in active mode.")
_CpfrLinkGroupExitTable_Object = MibTable
cpfrLinkGroupExitTable = _CpfrLinkGroupExitTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 14)
)
if mibBuilder.loadTexts:
    cpfrLinkGroupExitTable.setStatus("current")
if mibBuilder.loadTexts:
    cpfrLinkGroupExitTable.setDescription("This table lists the link group instances created by the system. It has an expansion dependent relationship on cpfrExitTable, containing zero or more rows for each cpfrExitEntry.")
_CpfrLinkGroupExitEntry_Object = MibTableRow
cpfrLinkGroupExitEntry = _CpfrLinkGroupExitEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 14, 1)
)
cpfrLinkGroupExitEntry.setIndexNames(
    (0, "CISCO-PFR-MIB", "cpfrMCIndex"),
    (0, "CISCO-PFR-MIB", "cpfrLinkGroupName"),
    (0, "CISCO-PFR-MIB", "cpfrLinkGroupIndex"),
)
if mibBuilder.loadTexts:
    cpfrLinkGroupExitEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpfrLinkGroupExitEntry.setDescription("An entry describing a link group configured for a PfR monitored or controlled external exit. A peer SNMP entity may create a link group for a PfR monitored or controlled exit by setting an instance of cpfrLinkGroupRowStatus to 'createAndWait' or 'createAndGo'. Observe that an implementation that does not support these option must specify these limitations in an agent capability statement. Other management entities (e.g., the local console) may create a link group for a PfR monitored or controlled external exit. In these cases, the system must automatically create a row in the cpfrLinkGroupExitTable. A peer SNMP entity may destroy a link group from a PfR monitored or controlled external exit by setting the corresponding instance of cpfrLinkGroupRowStatus to 'destroy'. Observe that an implementation that does not support this option must specify this limitation in an agent capability statement. Other management entities may destroy a link group from a PfR monitored or controlled external exit. In these cases, the system must automatically destroy the corresponding row in the cpfrLinkGroupExitTable. The system automatically destroys rows when the system or EMS/NMS destroys the corresponding entry in cpfrExitEntry.")


class _CpfrLinkGroupName_Type(SnmpAdminString):
    """Custom type cpfrLinkGroupName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CpfrLinkGroupName_Type.__name__ = "SnmpAdminString"
_CpfrLinkGroupName_Object = MibTableColumn
cpfrLinkGroupName = _CpfrLinkGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 14, 1, 1),
    _CpfrLinkGroupName_Type()
)
cpfrLinkGroupName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpfrLinkGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cpfrLinkGroupName.setDescription("This object indicates the name of a link-group.")
_CpfrLinkGroupIndex_Type = Unsigned32
_CpfrLinkGroupIndex_Object = MibTableColumn
cpfrLinkGroupIndex = _CpfrLinkGroupIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 14, 1, 2),
    _CpfrLinkGroupIndex_Type()
)
cpfrLinkGroupIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpfrLinkGroupIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpfrLinkGroupIndex.setDescription("This object indicates a unique arbitrary number identifying a specific instance in a link-group with the identical name.")


class _CpfrLinkGroupStorageType_Type(StorageType):
    """Custom type cpfrLinkGroupStorageType based on StorageType"""
    defaultValue = 3


_CpfrLinkGroupStorageType_Type.__name__ = "StorageType"
_CpfrLinkGroupStorageType_Object = MibTableColumn
cpfrLinkGroupStorageType = _CpfrLinkGroupStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 14, 1, 3),
    _CpfrLinkGroupStorageType_Type()
)
cpfrLinkGroupStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrLinkGroupStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cpfrLinkGroupStorageType.setDescription("This object specifies the memory realization of the row. The following columnar objects are allowed to be writable when the storageType of this entry is permanent(4): cpfrLinkGroupBRIndex, cpfrLinkGroupExitIndex.")
_CpfrLinkGroupRowStatus_Type = RowStatus
_CpfrLinkGroupRowStatus_Object = MibTableColumn
cpfrLinkGroupRowStatus = _CpfrLinkGroupRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 14, 1, 4),
    _CpfrLinkGroupRowStatus_Type()
)
cpfrLinkGroupRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrLinkGroupRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpfrLinkGroupRowStatus.setDescription("This object specifies the status of a NBAR application list. The following columnar objects must be valid in order to transition the row to the active state: None. The following columnar objects can be modified when the row is in the active state: None")
_CpfrLinkGroupBRIndex_Type = PfrBorderRouterIndex
_CpfrLinkGroupBRIndex_Object = MibTableColumn
cpfrLinkGroupBRIndex = _CpfrLinkGroupBRIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 14, 1, 5),
    _CpfrLinkGroupBRIndex_Type()
)
cpfrLinkGroupBRIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrLinkGroupBRIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpfrLinkGroupBRIndex.setDescription("This object specifies the PfR BR on which the exit related to this link group is configured.")
_CpfrLinkGroupExitIndex_Type = PfrExitIndex
_CpfrLinkGroupExitIndex_Object = MibTableColumn
cpfrLinkGroupExitIndex = _CpfrLinkGroupExitIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 14, 1, 6),
    _CpfrLinkGroupExitIndex_Type()
)
cpfrLinkGroupExitIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrLinkGroupExitIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpfrLinkGroupExitIndex.setDescription("This object specifies the exit, identified by this index, in combination with cpfrLinkGroupBRIndex, in cpfrExitTable.")


class _CpfrLinkGroupType_Type(Integer32):
    """Custom type cpfrLinkGroupType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("primaryLinkGroup", 1),
          ("fallbackLinkGroup", 2),
          ("none", 3))
    )


_CpfrLinkGroupType_Type.__name__ = "Integer32"
_CpfrLinkGroupType_Object = MibTableColumn
cpfrLinkGroupType = _CpfrLinkGroupType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 14, 1, 7),
    _CpfrLinkGroupType_Type()
)
cpfrLinkGroupType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfrLinkGroupType.setStatus("current")
if mibBuilder.loadTexts:
    cpfrLinkGroupType.setDescription("This object indicates PfR Link-Group type. 'primaryLinkGroup' primary link-group 'fallbackLinkGroup' fallback link-group 'none' There is no link-group.")
_CpfrNbarApplListTable_Object = MibTable
cpfrNbarApplListTable = _CpfrNbarApplListTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 15)
)
if mibBuilder.loadTexts:
    cpfrNbarApplListTable.setStatus("current")
if mibBuilder.loadTexts:
    cpfrNbarApplListTable.setDescription("This table lists the NBAR list instances created by the system. This table has an expansion dependent relationship on cpfrMatchTable and cpfrLearnListTable, containing zero or more rows for each cpfrMatchEntry and cpfrLearnListEntry.")
_CpfrNbarApplListEntry_Object = MibTableRow
cpfrNbarApplListEntry = _CpfrNbarApplListEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 15, 1)
)
cpfrNbarApplListEntry.setIndexNames(
    (0, "CISCO-PFR-MIB", "cpfrNbarApplListName"),
    (0, "CISCO-PFR-MIB", "cpfrNbarApplIndex"),
)
if mibBuilder.loadTexts:
    cpfrNbarApplListEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpfrNbarApplListEntry.setDescription("An entry describing a NBAR application configured in PfR. A peer SNMP entity may create an NBAR application entry by setting an instance of cpfrNbarApplListRowStatus to 'createAndWait' or 'createAndGo'. Observe that an implementation that does not support these option must specify these limitations in an agent capability statement. Other management entities (e.g., the local console) may create a NBAR application. In these cases, the system must automatically create a row in the cpfrNbarApplListTable. A peer SNMP entity may destroy a NBAR application by setting the corresponding instance of cpfrNbarApplListRow Status to 'destroy'. Observe that an implementation that does not support this option must specify this limitation in an agent capability statement. Other management entities may destroy an NBAR application. In these cases, the system must automatically destroy the corresponding row in the cpfrNbarApplListTable. The system automatically destroys rows when the system or EMS/NMS destroys the corresponding entry in cpfrMatchEntry and cpfrLearnListEntry.")


class _CpfrNbarApplListName_Type(SnmpAdminString):
    """Custom type cpfrNbarApplListName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CpfrNbarApplListName_Type.__name__ = "SnmpAdminString"
_CpfrNbarApplListName_Object = MibTableColumn
cpfrNbarApplListName = _CpfrNbarApplListName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 15, 1, 1),
    _CpfrNbarApplListName_Type()
)
cpfrNbarApplListName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpfrNbarApplListName.setStatus("current")
if mibBuilder.loadTexts:
    cpfrNbarApplListName.setDescription("This object indicates the name of a NBAR application list.")
_CpfrNbarApplIndex_Type = Unsigned32
_CpfrNbarApplIndex_Object = MibTableColumn
cpfrNbarApplIndex = _CpfrNbarApplIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 15, 1, 2),
    _CpfrNbarApplIndex_Type()
)
cpfrNbarApplIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpfrNbarApplIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpfrNbarApplIndex.setDescription("This object indicates a unique arbitrary number identifying a specific protocol in a PfR NBAR Application List.")


class _CpfrNbarApplListStorageType_Type(StorageType):
    """Custom type cpfrNbarApplListStorageType based on StorageType"""
    defaultValue = 3


_CpfrNbarApplListStorageType_Type.__name__ = "StorageType"
_CpfrNbarApplListStorageType_Object = MibTableColumn
cpfrNbarApplListStorageType = _CpfrNbarApplListStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 15, 1, 3),
    _CpfrNbarApplListStorageType_Type()
)
cpfrNbarApplListStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrNbarApplListStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cpfrNbarApplListStorageType.setDescription("This object specifies the memory realization of the row. The following columnar objects are allowed to be writable when the storageType of this conceptual row is permanent(4): cpfrNbarApplPdIndex.")
_CpfrNbarApplListRowStatus_Type = RowStatus
_CpfrNbarApplListRowStatus_Object = MibTableColumn
cpfrNbarApplListRowStatus = _CpfrNbarApplListRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 15, 1, 4),
    _CpfrNbarApplListRowStatus_Type()
)
cpfrNbarApplListRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrNbarApplListRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpfrNbarApplListRowStatus.setDescription("This object specifies the status of a NBAR application list. The following columnar objects must be valid in order to transition the row to the active state: None. The following columnar objects can be modified when the row is in the active state: None")
_CpfrNbarApplPdIndex_Type = CiscoPdProtocolIndex
_CpfrNbarApplPdIndex_Object = MibTableColumn
cpfrNbarApplPdIndex = _CpfrNbarApplPdIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 1, 15, 1, 5),
    _CpfrNbarApplPdIndex_Type()
)
cpfrNbarApplPdIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpfrNbarApplPdIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpfrNbarApplPdIndex.setDescription("This object indicates the application or protocol recognized by NBAR. The value of this object points to an entry in cnpdSupportedProtocolsTable, which describes the recognized protocol and is defined in CISCO-NBAR-PROTOCOL-DISCOVERY-MIB.")
_CiscoPfrMIBConform_ObjectIdentity = ObjectIdentity
ciscoPfrMIBConform = _CiscoPfrMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 2)
)
_CiscoPfrMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoPfrMIBCompliances = _CiscoPfrMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 2, 1)
)
_CiscoPfrMIBGroups_ObjectIdentity = ObjectIdentity
ciscoPfrMIBGroups = _CiscoPfrMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 2, 2)
)

# Managed Objects groups

cpfrMasterControllerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 2, 2, 1)
)
cpfrMasterControllerGroup.setObjects(
      *(("CISCO-PFR-MIB", "cpfrMCStorageType"),
        ("CISCO-PFR-MIB", "cpfrMCRowStatus"),
        ("CISCO-PFR-MIB", "cpfrMCKeepAliveTimer"),
        ("CISCO-PFR-MIB", "cpfrMCMaxPrefixTotal"),
        ("CISCO-PFR-MIB", "cpfrMCMaxPrefixLearn"),
        ("CISCO-PFR-MIB", "cpfrMCEntranceLinksMaxUtil"),
        ("CISCO-PFR-MIB", "cpfrMCExitLinksMaxUtil"),
        ("CISCO-PFR-MIB", "cpfrMCPortNumber"),
        ("CISCO-PFR-MIB", "cpfrMCTracerouteProbeDelay"),
        ("CISCO-PFR-MIB", "cpfrMCRsvpPostDialDelay"),
        ("CISCO-PFR-MIB", "cpfrMCRsvpSignalingRetries"),
        ("CISCO-PFR-MIB", "cpfrMCNetflowExporter"),
        ("CISCO-PFR-MIB", "cpfrMCAdminStatus"),
        ("CISCO-PFR-MIB", "cpfrMCOperStatus"),
        ("CISCO-PFR-MIB", "cpfrMCConnStatus"),
        ("CISCO-PFR-MIB", "cpfrMCNumofBorderRouters"),
        ("CISCO-PFR-MIB", "cpfrMCNumofExits"),
        ("CISCO-PFR-MIB", "cpfrMCLearnState"),
        ("CISCO-PFR-MIB", "cpfrMCLearnStateTimeRemain"),
        ("CISCO-PFR-MIB", "cpfrMCPrefixCount"),
        ("CISCO-PFR-MIB", "cpfrMCPrefixLearned"),
        ("CISCO-PFR-MIB", "cpfrMCPrefixConfigured"),
        ("CISCO-PFR-MIB", "cpfrMCPbrMet"),
        ("CISCO-PFR-MIB", "cpfrMapStorageType"),
        ("CISCO-PFR-MIB", "cpfrMapRowStatus"),
        ("CISCO-PFR-MIB", "cpfrMapName"),
        ("CISCO-PFR-MIB", "cpfrMapBackoffMinTimer"),
        ("CISCO-PFR-MIB", "cpfrMapBackoffMaxTimer"),
        ("CISCO-PFR-MIB", "cpfrMapBackoffStepTimer"),
        ("CISCO-PFR-MIB", "cpfrMapDelayType"),
        ("CISCO-PFR-MIB", "cpfrMapDelayRelativePercent"),
        ("CISCO-PFR-MIB", "cpfrMapDelayThresholdMax"),
        ("CISCO-PFR-MIB", "cpfrMapHolddownTimer"),
        ("CISCO-PFR-MIB", "cpfrMapPrefixForwardInterface"),
        ("CISCO-PFR-MIB", "cpfrMapJitterThresholdMax"),
        ("CISCO-PFR-MIB", "cpfrMapLinkGroupName"),
        ("CISCO-PFR-MIB", "cpfrMapFallbackLinkGroupName"),
        ("CISCO-PFR-MIB", "cpfrMapLossType"),
        ("CISCO-PFR-MIB", "cpfrMapLossRelativeAvg"),
        ("CISCO-PFR-MIB", "cpfrMapLossThresholdMax"),
        ("CISCO-PFR-MIB", "cpfrMapModeMonitor"),
        ("CISCO-PFR-MIB", "cpfrMapModeRouteOpts"),
        ("CISCO-PFR-MIB", "cpfrMapRouteMetricBgpLocalPref"),
        ("CISCO-PFR-MIB", "cpfrMapRouteMetricEigrpTagCommunity"),
        ("CISCO-PFR-MIB", "cpfrMapRouteMetricStaticTag"),
        ("CISCO-PFR-MIB", "cpfrMapModeSelectExitType"),
        ("CISCO-PFR-MIB", "cpfrMapMOSThresholdMin"),
        ("CISCO-PFR-MIB", "cpfrMapMOSPercentage"),
        ("CISCO-PFR-MIB", "cpfrMapNextHopAddressType"),
        ("CISCO-PFR-MIB", "cpfrMapNextHopAddress"),
        ("CISCO-PFR-MIB", "cpfrMapPeriodicTimer"),
        ("CISCO-PFR-MIB", "cpfrMapActiveProbeFrequency"),
        ("CISCO-PFR-MIB", "cpfrMapActiveProbePackets"),
        ("CISCO-PFR-MIB", "cpfrMapTracerouteReporting"),
        ("CISCO-PFR-MIB", "cpfrMapUnreachableType"),
        ("CISCO-PFR-MIB", "cpfrMapUnreachableRelativeAvg"),
        ("CISCO-PFR-MIB", "cpfrMapUnreachableThresholdMax"),
        ("CISCO-PFR-MIB", "cpfrMapRoundRobinResolver"),
        ("CISCO-PFR-MIB", "cpfrMatchValid"),
        ("CISCO-PFR-MIB", "cpfrMatchAddrAccessList"),
        ("CISCO-PFR-MIB", "cpfrMatchAddrPrefixList"),
        ("CISCO-PFR-MIB", "cpfrMatchAddrPrefixInside"),
        ("CISCO-PFR-MIB", "cpfrMatchLearnMode"),
        ("CISCO-PFR-MIB", "cpfrMatchLearnListName"),
        ("CISCO-PFR-MIB", "cpfrMatchTCNbarListName"),
        ("CISCO-PFR-MIB", "cpfrMatchTCNbarApplPfxList"),
        ("CISCO-PFR-MIB", "cpfrMatchTCPfxInside"),
        ("CISCO-PFR-MIB", "cpfrLearnListStorageType"),
        ("CISCO-PFR-MIB", "cpfrLearnListRowStatus"),
        ("CISCO-PFR-MIB", "cpfrLearnListReferenceName"),
        ("CISCO-PFR-MIB", "cpfrLearnListSequenceNum"),
        ("CISCO-PFR-MIB", "cpfrLearnListMethod"),
        ("CISCO-PFR-MIB", "cpfrLearnListAclName"),
        ("CISCO-PFR-MIB", "cpfrLearnListPfxName"),
        ("CISCO-PFR-MIB", "cpfrLearnListPfxInside"),
        ("CISCO-PFR-MIB", "cpfrLearnListNbarAppl"),
        ("CISCO-PFR-MIB", "cpfrLearnListFilterPfxName"),
        ("CISCO-PFR-MIB", "cpfrActiveProbeStorageType"),
        ("CISCO-PFR-MIB", "cpfrActiveProbeRowStatus"),
        ("CISCO-PFR-MIB", "cpfrActiveProbeType"),
        ("CISCO-PFR-MIB", "cpfrActiveProbeTargetAddressType"),
        ("CISCO-PFR-MIB", "cpfrActiveProbeTargetAddress"),
        ("CISCO-PFR-MIB", "cpfrActiveProbeTargetPortNumber"),
        ("CISCO-PFR-MIB", "cpfrActiveProbePfrMapIndex"),
        ("CISCO-PFR-MIB", "cpfrActiveProbeDscpValue"),
        ("CISCO-PFR-MIB", "cpfrActiveProbeCodecName"),
        ("CISCO-PFR-MIB", "cpfrActiveProbeMapIndex"),
        ("CISCO-PFR-MIB", "cpfrActiveProbeMapPolicyIndex"),
        ("CISCO-PFR-MIB", "cpfrActiveProbeAdminStatus"),
        ("CISCO-PFR-MIB", "cpfrActiveProbeOperStatus"),
        ("CISCO-PFR-MIB", "cpfrActiveProbeAssignedPfxAddressType"),
        ("CISCO-PFR-MIB", "cpfrActiveProbeAssignedPfxAddress"),
        ("CISCO-PFR-MIB", "cpfrActiveProbeAssignedPfxLen"),
        ("CISCO-PFR-MIB", "cpfrActiveProbeMethod"),
        ("CISCO-PFR-MIB", "cpfrResolveStorageType"),
        ("CISCO-PFR-MIB", "cpfrResolveRowStatus"),
        ("CISCO-PFR-MIB", "cpfrResolvePolicyType"),
        ("CISCO-PFR-MIB", "cpfrResolveVariance"),
        ("CISCO-PFR-MIB", "cpfrResolveMapIndex"),
        ("CISCO-PFR-MIB", "cpfrResolveMapPolicyIndex"),
        ("CISCO-PFR-MIB", "cpfrLearnAggregationType"),
        ("CISCO-PFR-MIB", "cpfrLearnAggregationPrefixLen"),
        ("CISCO-PFR-MIB", "cpfrLearnMethod"),
        ("CISCO-PFR-MIB", "cpfrLearnExpireType"),
        ("CISCO-PFR-MIB", "cpfrLearnExpireSessionNum"),
        ("CISCO-PFR-MIB", "cpfrLearnExpireTime"),
        ("CISCO-PFR-MIB", "cpfrLearnMonitorPeriod"),
        ("CISCO-PFR-MIB", "cpfrLearnPeriodInterval"),
        ("CISCO-PFR-MIB", "cpfrLearnPrefixesNumber"),
        ("CISCO-PFR-MIB", "cpfrLearnAggAccesslistName"),
        ("CISCO-PFR-MIB", "cpfrLearnFilterAccessListName"),
        ("CISCO-PFR-MIB", "cpfrNbarApplListStorageType"),
        ("CISCO-PFR-MIB", "cpfrNbarApplListRowStatus"),
        ("CISCO-PFR-MIB", "cpfrNbarApplPdIndex"),
        ("CISCO-PFR-MIB", "cpfrResolvePriority"),
        ("CISCO-PFR-MIB", "cpfrMCMapIndex"))
)
if mibBuilder.loadTexts:
    cpfrMasterControllerGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMasterControllerGroup.setDescription("This group contains objects describing PfR MCs and policy maps.")

cpfrBorderRouterGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 2, 2, 2)
)
cpfrBorderRouterGroup.setObjects(
      *(("CISCO-PFR-MIB", "cpfrBRStorageType"),
        ("CISCO-PFR-MIB", "cpfrBRRowStatus"),
        ("CISCO-PFR-MIB", "cpfrBRAddressType"),
        ("CISCO-PFR-MIB", "cpfrBRAddress"),
        ("CISCO-PFR-MIB", "cpfrBRKeyName"),
        ("CISCO-PFR-MIB", "cpfrBROperStatus"),
        ("CISCO-PFR-MIB", "cpfrBRConnStatus"),
        ("CISCO-PFR-MIB", "cpfrBRUpTime"),
        ("CISCO-PFR-MIB", "cpfrBRConnFailureReason"),
        ("CISCO-PFR-MIB", "cpfrBRAuthFailCount"),
        ("CISCO-PFR-MIB", "cpfrExitStorageType"),
        ("CISCO-PFR-MIB", "cpfrExitRowStatus"),
        ("CISCO-PFR-MIB", "cpfrExitName"),
        ("CISCO-PFR-MIB", "cpfrExitType"),
        ("CISCO-PFR-MIB", "cpfrDowngradeBgpCommunity"),
        ("CISCO-PFR-MIB", "cpfrExitMaxUtilRxType"),
        ("CISCO-PFR-MIB", "cpfrExitMaxUtilRxAbsolute"),
        ("CISCO-PFR-MIB", "cpfrExitMaxUtilRxPercentage"),
        ("CISCO-PFR-MIB", "cpfrExitMaxUtilTxType"),
        ("CISCO-PFR-MIB", "cpfrExitMaxUtilTxAbsolute"),
        ("CISCO-PFR-MIB", "cpfrExitMaxUtilTxPercentage"),
        ("CISCO-PFR-MIB", "cpfrExitCostCalcMethod"),
        ("CISCO-PFR-MIB", "cpfrExitCostDiscard"),
        ("CISCO-PFR-MIB", "cpfrExitCostDiscardType"),
        ("CISCO-PFR-MIB", "cpfrExitCostDiscardAbsolute"),
        ("CISCO-PFR-MIB", "cpfrExitCostDiscardPercent"),
        ("CISCO-PFR-MIB", "cpfrExitCostEndDayOfMonth"),
        ("CISCO-PFR-MIB", "cpfrExitCostEndOffsetType"),
        ("CISCO-PFR-MIB", "cpfrExitCostEndOffset"),
        ("CISCO-PFR-MIB", "cpfrExitCostFixedFeeCost"),
        ("CISCO-PFR-MIB", "cpfrExitCostNickName"),
        ("CISCO-PFR-MIB", "cpfrExitCostSamplingPeriod"),
        ("CISCO-PFR-MIB", "cpfrExitCostRollupPeriod"),
        ("CISCO-PFR-MIB", "cpfrExitCostSummerTimeStart"),
        ("CISCO-PFR-MIB", "cpfrExitCostSummerTimeOffset"),
        ("CISCO-PFR-MIB", "cpfrExitCostSummerTimeEnd"),
        ("CISCO-PFR-MIB", "cpfrExitCapacity"),
        ("CISCO-PFR-MIB", "cpfrExitRxBandwidth"),
        ("CISCO-PFR-MIB", "cpfrExitTxBandwidth"),
        ("CISCO-PFR-MIB", "cpfrExitTxLoad"),
        ("CISCO-PFR-MIB", "cpfrExitNickName"),
        ("CISCO-PFR-MIB", "cpfrExitCost1"),
        ("CISCO-PFR-MIB", "cpfrExitSustainedUtil1"),
        ("CISCO-PFR-MIB", "cpfrExitCost2"),
        ("CISCO-PFR-MIB", "cpfrExitSustainedUtil2"),
        ("CISCO-PFR-MIB", "cpfrExitCost3"),
        ("CISCO-PFR-MIB", "cpfrExitSustainedUtil3"),
        ("CISCO-PFR-MIB", "cpfrExitRollupTotal"),
        ("CISCO-PFR-MIB", "cpfrExitRollupDiscard"),
        ("CISCO-PFR-MIB", "cpfrExitRollupLeft"),
        ("CISCO-PFR-MIB", "cpfrExitRollupCollected"),
        ("CISCO-PFR-MIB", "cpfrExitRollupMomTgtUtil"),
        ("CISCO-PFR-MIB", "cpfrExitRollupStartingTgtUtil"),
        ("CISCO-PFR-MIB", "cpfrExitRollupCurrentTgtUtil"),
        ("CISCO-PFR-MIB", "cpfrExitRollupCumRxBytes"),
        ("CISCO-PFR-MIB", "cpfrExitRollupCumTxBytes"),
        ("CISCO-PFR-MIB", "cpfrExitRollupTimeRemain"),
        ("CISCO-PFR-MIB", "cpfrExitOperStatus"),
        ("CISCO-PFR-MIB", "cpfrExitRsvpBandwidthPool"),
        ("CISCO-PFR-MIB", "cpfrExitCostTierStorageType"),
        ("CISCO-PFR-MIB", "cpfrExitCostTierRowStatus"),
        ("CISCO-PFR-MIB", "cpfrExitCostTierFee"),
        ("CISCO-PFR-MIB", "cpfrLinkGroupStorageType"),
        ("CISCO-PFR-MIB", "cpfrLinkGroupRowStatus"),
        ("CISCO-PFR-MIB", "cpfrLinkGroupBRIndex"),
        ("CISCO-PFR-MIB", "cpfrLinkGroupExitIndex"),
        ("CISCO-PFR-MIB", "cpfrExitRxLoad"))
)
if mibBuilder.loadTexts:
    cpfrBorderRouterGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpfrBorderRouterGroup.setDescription("This group contains objects describing PfR Border Router and Exits.")

cpfrTrafficClassGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 2, 2, 3)
)
cpfrTrafficClassGroup.setObjects(
      *(("CISCO-PFR-MIB", "cpfrTrafficClassValid"),
        ("CISCO-PFR-MIB", "cpfrTCSrcPrefixType"),
        ("CISCO-PFR-MIB", "cpfrTCSrcPrefix"),
        ("CISCO-PFR-MIB", "cpfrTCSrcPrefixLen"),
        ("CISCO-PFR-MIB", "cpfrTCSrcMinPort"),
        ("CISCO-PFR-MIB", "cpfrTCDstPrefixType"),
        ("CISCO-PFR-MIB", "cpfrTCDstPrefix"),
        ("CISCO-PFR-MIB", "cpfrTCDstPrefixLen"),
        ("CISCO-PFR-MIB", "cpfrTCDstMinPort"),
        ("CISCO-PFR-MIB", "cpfrTCDscpValue"),
        ("CISCO-PFR-MIB", "cpfrTCProtocol"),
        ("CISCO-PFR-MIB", "cpfrTCNbarApplication"),
        ("CISCO-PFR-MIB", "cpfrTCBRIndex"),
        ("CISCO-PFR-MIB", "cpfrTCBRExitIndex"),
        ("CISCO-PFR-MIB", "cpfrTCMapIndex"),
        ("CISCO-PFR-MIB", "cpfrTCMapPolicyIndex"),
        ("CISCO-PFR-MIB", "cpfrTCStatus"),
        ("CISCO-PFR-MIB", "cpfrTCSType"),
        ("CISCO-PFR-MIB", "cpfrTCSLearnListIndex"),
        ("CISCO-PFR-MIB", "cpfrTCSTimeOnCurrExit"),
        ("CISCO-PFR-MIB", "cpfrTCSControlState"),
        ("CISCO-PFR-MIB", "cpfrTCSControlBy"),
        ("CISCO-PFR-MIB", "cpfrTCSTimeRemainCurrState"),
        ("CISCO-PFR-MIB", "cpfrTCSLastOOPEventTime"),
        ("CISCO-PFR-MIB", "cpfrTCSLastOOPReason"),
        ("CISCO-PFR-MIB", "cpfrTCSLastRouteChangeEvent"),
        ("CISCO-PFR-MIB", "cpfrTCSLastRouteChangeReason"),
        ("CISCO-PFR-MIB", "cpfrTCMLastUpdateTime"),
        ("CISCO-PFR-MIB", "cpfrTCMAge"),
        ("CISCO-PFR-MIB", "cpfrTCMetricsValid"),
        ("CISCO-PFR-MIB", "cpfrTCMActiveSTJitterAvg"),
        ("CISCO-PFR-MIB", "cpfrTCMMOSPercentage"),
        ("CISCO-PFR-MIB", "cpfrTCMAttempts"),
        ("CISCO-PFR-MIB", "cpfrTCMPackets"),
        ("CISCO-PFR-MIB", "cpfrTCMPassiveSTUnreachableAvg"),
        ("CISCO-PFR-MIB", "cpfrTCMPassiveSTDelayAvg"),
        ("CISCO-PFR-MIB", "cpfrTCMPassiveSTLossAvg"),
        ("CISCO-PFR-MIB", "cpfrTCMActiveSTUnreachableAvg"),
        ("CISCO-PFR-MIB", "cpfrTCMActiveSTDelayAvg"),
        ("CISCO-PFR-MIB", "cpfrTCMPassiveLTUnreachableAvg"),
        ("CISCO-PFR-MIB", "cpfrTCMPassiveLTDelayAvg"),
        ("CISCO-PFR-MIB", "cpfrTCMPassiveLTLossAvg"),
        ("CISCO-PFR-MIB", "cpfrTCMActiveLTUnreachableAvg"),
        ("CISCO-PFR-MIB", "cpfrTCMActiveLTDelayAvg"),
        ("CISCO-PFR-MIB", "cpfrTCSrcMaxPort"),
        ("CISCO-PFR-MIB", "cpfrTCDstMaxPort"))
)
if mibBuilder.loadTexts:
    cpfrTrafficClassGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpfrTrafficClassGroup.setDescription("This group contains objects describing PfR TCs.")

cpfrMasterControllerGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 2, 2, 4)
)
cpfrMasterControllerGroupRev1.setObjects(
      *(("CISCO-PFR-MIB", "cpfrMCLoggingAdminStatus"),
        ("CISCO-PFR-MIB", "cpfrMCControlMode"),
        ("CISCO-PFR-MIB", "cpfrMCClear"),
        ("CISCO-PFR-MIB", "cpfrMapEventNotifCtrlType"),
        ("CISCO-PFR-MIB", "cpfrMapEventNotifCtrlThreshold"),
        ("CISCO-PFR-MIB", "cpfrMapEventTCCount"),
        ("CISCO-PFR-MIB", "cpfrMCLastClearTime"),
        ("CISCO-PFR-MIB", "cpfrMCNotifisControl"),
        ("CISCO-PFR-MIB", "cpfrMCChangeConfigType"),
        ("CISCO-PFR-MIB", "cpfrMCChangeConfigValue"))
)
if mibBuilder.loadTexts:
    cpfrMasterControllerGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cpfrMasterControllerGroupRev1.setDescription("This group contains new objects describing PfR MCs and policy maps.")

cpfrBorderRouterGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 2, 2, 5)
)
cpfrBorderRouterGroupRev1.setObjects(
    ("CISCO-PFR-MIB", "cpfrLinkGroupType")
)
if mibBuilder.loadTexts:
    cpfrBorderRouterGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cpfrBorderRouterGroupRev1.setDescription("This group contains objects describing PfR Border Router and Exits.")


# Notification objects

cpfrMCStatusChangeNotify = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 0, 1)
)
cpfrMCStatusChangeNotify.setObjects(
      *(("CISCO-PFR-MIB", "cpfrMCChangeConfigType"),
        ("CISCO-PFR-MIB", "cpfrMCChangeConfigValue"))
)
if mibBuilder.loadTexts:
    cpfrMCStatusChangeNotify.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpfrMCStatusChangeNotify.setDescription("The device generates this notification when one of cpfrMCLoggingAdminStatus, cpfrMCAdminStatus, cpfrMCControlMode, cpfrMCClear, on PfR master controller is changed.")

cpfrBRStatusChangeNotify = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 0, 2)
)
cpfrBRStatusChangeNotify.setObjects(
      *(("CISCO-PFR-MIB", "cpfrBRAddressType"),
        ("CISCO-PFR-MIB", "cpfrBRAddress"),
        ("CISCO-PFR-MIB", "cpfrBROperStatus"),
        ("CISCO-PFR-MIB", "cpfrBRConnStatus"),
        ("CISCO-PFR-MIB", "cpfrBRConnFailureReason"))
)
if mibBuilder.loadTexts:
    cpfrBRStatusChangeNotify.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpfrBRStatusChangeNotify.setDescription("The device generates this notification when the master controller detects a status change with a border router.")

cpfrExitStatusChangeNotify = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 0, 3)
)
cpfrExitStatusChangeNotify.setObjects(
      *(("CISCO-PFR-MIB", "cpfrExitName"),
        ("CISCO-PFR-MIB", "cpfrExitType"),
        ("CISCO-PFR-MIB", "cpfrExitOperStatus"),
        ("CISCO-PFR-MIB", "cpfrBRAddressType"),
        ("CISCO-PFR-MIB", "cpfrBRAddress"))
)
if mibBuilder.loadTexts:
    cpfrExitStatusChangeNotify.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpfrExitStatusChangeNotify.setDescription("The device generates this notification when the master controller detects a status change with an exit link.")

cpfrTrafficClassEventNotify = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 0, 4)
)
cpfrTrafficClassEventNotify.setObjects(
      *(("CISCO-PFR-MIB", "cpfrTCStatus"),
        ("CISCO-PFR-MIB", "cpfrTCSLastOOPReason"),
        ("CISCO-PFR-MIB", "cpfrBRAddressType"),
        ("CISCO-PFR-MIB", "cpfrBRAddress"),
        ("CISCO-PFR-MIB", "cpfrExitName"),
        ("CISCO-PFR-MIB", "cpfrLinkGroupType"))
)
if mibBuilder.loadTexts:
    cpfrTrafficClassEventNotify.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpfrTrafficClassEventNotify.setDescription("The device generates this notification when the master controller detects a traffic class status event.")

cpfrTCInpolicyThresholdBelowNotify = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 0, 5)
)
cpfrTCInpolicyThresholdBelowNotify.setObjects(
      *(("CISCO-PFR-MIB", "cpfrMapEventNotifCtrlType"),
        ("CISCO-PFR-MIB", "cpfrMapEventNotifCtrlThreshold"),
        ("CISCO-PFR-MIB", "cpfrMapEventTCCount"))
)
if mibBuilder.loadTexts:
    cpfrTCInpolicyThresholdBelowNotify.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpfrTCInpolicyThresholdBelowNotify.setDescription("The device generates this notification, when the master controller detects number of in-policy traffic class falls below the configured threshold.")

cpfrTCPrimaryThresholdBelowNotify = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 0, 6)
)
cpfrTCPrimaryThresholdBelowNotify.setObjects(
      *(("CISCO-PFR-MIB", "cpfrMapEventNotifCtrlType"),
        ("CISCO-PFR-MIB", "cpfrMapEventNotifCtrlThreshold"),
        ("CISCO-PFR-MIB", "cpfrMapEventTCCount"))
)
if mibBuilder.loadTexts:
    cpfrTCPrimaryThresholdBelowNotify.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpfrTCPrimaryThresholdBelowNotify.setDescription("The device generates this notification, when the master controller detects number of in-policy traffic classes at primary link group falls below the configured threshold.")


# Notifications groups

cpfrMCNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 2, 2, 6)
)
cpfrMCNotificationGroup.setObjects(
      *(("CISCO-PFR-MIB", "cpfrBRStatusChangeNotify"),
        ("CISCO-PFR-MIB", "cpfrExitStatusChangeNotify"),
        ("CISCO-PFR-MIB", "cpfrTrafficClassEventNotify"),
        ("CISCO-PFR-MIB", "cpfrTCInpolicyThresholdBelowNotify"),
        ("CISCO-PFR-MIB", "cpfrTCPrimaryThresholdBelowNotify"),
        ("CISCO-PFR-MIB", "cpfrMCStatusChangeNotify"))
)
if mibBuilder.loadTexts:
    cpfrMCNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpfrMCNotificationGroup.setDescription("A collection of PfR MC notifications.")


# Agent capabilities


# Module compliance

ciscoPfrMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 2, 1, 1)
)
ciscoPfrMIBCompliance.setObjects(
      *(("CISCO-PFR-MIB", "cpfrMasterControllerGroup"),
        ("CISCO-PFR-MIB", "cpfrBorderRouterGroup"),
        ("CISCO-PFR-MIB", "cpfrTrafficClassGroup"))
)
if mibBuilder.loadTexts:
    ciscoPfrMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoPfrMIBCompliance.setDescription("This compliance statement specifies the minimal requirements an implementation must meet in order to claim full compliance with the definition of the CISCO-PFR-MIB.")

ciscoPfrMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 772, 2, 1, 2)
)
ciscoPfrMIBComplianceRev1.setObjects(
      *(("CISCO-PFR-MIB", "cpfrMasterControllerGroup"),
        ("CISCO-PFR-MIB", "cpfrBorderRouterGroup"),
        ("CISCO-PFR-MIB", "cpfrTrafficClassGroup"),
        ("CISCO-PFR-MIB", "cpfrMasterControllerGroupRev1"),
        ("CISCO-PFR-MIB", "cpfrBorderRouterGroupRev1"),
        ("CISCO-PFR-MIB", "cpfrMCNotificationGroup"))
)
if mibBuilder.loadTexts:
    ciscoPfrMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoPfrMIBComplianceRev1.setDescription("This compliance statement specifies the new minimal requirements an implementation must meet in order to claim full compliance with the definition of the CISCO-PFR-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-PFR-MIB",
    **{"PfrMetricPolicyType": PfrMetricPolicyType,
       "PfrLastUncontrolReason": PfrLastUncontrolReason,
       "PfRMasterControllerIndex": PfRMasterControllerIndex,
       "PfrBorderRouterIndex": PfrBorderRouterIndex,
       "PfrExitIndex": PfrExitIndex,
       "PfrMapIndex": PfrMapIndex,
       "PfrMapPolicyIndex": PfrMapPolicyIndex,
       "PfrMapIndexOrZero": PfrMapIndexOrZero,
       "PfrLearnListIndex": PfrLearnListIndex,
       "PfrLearnListIndexOrZero": PfrLearnListIndexOrZero,
       "PfrResolvePolicyType": PfrResolvePolicyType,
       "ciscoPfrMIB": ciscoPfrMIB,
       "ciscoPfrMIBNotifs": ciscoPfrMIBNotifs,
       "cpfrMCStatusChangeNotify": cpfrMCStatusChangeNotify,
       "cpfrBRStatusChangeNotify": cpfrBRStatusChangeNotify,
       "cpfrExitStatusChangeNotify": cpfrExitStatusChangeNotify,
       "cpfrTrafficClassEventNotify": cpfrTrafficClassEventNotify,
       "cpfrTCInpolicyThresholdBelowNotify": cpfrTCInpolicyThresholdBelowNotify,
       "cpfrTCPrimaryThresholdBelowNotify": cpfrTCPrimaryThresholdBelowNotify,
       "ciscoPfrMIBObjects": ciscoPfrMIBObjects,
       "cpfrMCTable": cpfrMCTable,
       "cpfrMCEntry": cpfrMCEntry,
       "cpfrMCIndex": cpfrMCIndex,
       "cpfrMCStorageType": cpfrMCStorageType,
       "cpfrMCRowStatus": cpfrMCRowStatus,
       "cpfrMCMapIndex": cpfrMCMapIndex,
       "cpfrMCKeepAliveTimer": cpfrMCKeepAliveTimer,
       "cpfrMCMaxPrefixTotal": cpfrMCMaxPrefixTotal,
       "cpfrMCMaxPrefixLearn": cpfrMCMaxPrefixLearn,
       "cpfrMCEntranceLinksMaxUtil": cpfrMCEntranceLinksMaxUtil,
       "cpfrMCExitLinksMaxUtil": cpfrMCExitLinksMaxUtil,
       "cpfrMCPortNumber": cpfrMCPortNumber,
       "cpfrMCTracerouteProbeDelay": cpfrMCTracerouteProbeDelay,
       "cpfrMCRsvpPostDialDelay": cpfrMCRsvpPostDialDelay,
       "cpfrMCRsvpSignalingRetries": cpfrMCRsvpSignalingRetries,
       "cpfrMCNetflowExporter": cpfrMCNetflowExporter,
       "cpfrMCAdminStatus": cpfrMCAdminStatus,
       "cpfrMCOperStatus": cpfrMCOperStatus,
       "cpfrMCConnStatus": cpfrMCConnStatus,
       "cpfrMCNumofBorderRouters": cpfrMCNumofBorderRouters,
       "cpfrMCNumofExits": cpfrMCNumofExits,
       "cpfrMCLearnState": cpfrMCLearnState,
       "cpfrMCLearnStateTimeRemain": cpfrMCLearnStateTimeRemain,
       "cpfrMCPrefixCount": cpfrMCPrefixCount,
       "cpfrMCPrefixLearned": cpfrMCPrefixLearned,
       "cpfrMCPrefixConfigured": cpfrMCPrefixConfigured,
       "cpfrMCPbrMet": cpfrMCPbrMet,
       "cpfrMCLoggingAdminStatus": cpfrMCLoggingAdminStatus,
       "cpfrMCControlMode": cpfrMCControlMode,
       "cpfrMCClear": cpfrMCClear,
       "cpfrMCLastClearTime": cpfrMCLastClearTime,
       "cpfrMCNotifisControl": cpfrMCNotifisControl,
       "cpfrMCChangeConfigType": cpfrMCChangeConfigType,
       "cpfrMCChangeConfigValue": cpfrMCChangeConfigValue,
       "cpfrMapTable": cpfrMapTable,
       "cpfrMapEntry": cpfrMapEntry,
       "cpfrMapIndex": cpfrMapIndex,
       "cpfrMapPolicyIndex": cpfrMapPolicyIndex,
       "cpfrMapStorageType": cpfrMapStorageType,
       "cpfrMapRowStatus": cpfrMapRowStatus,
       "cpfrMapName": cpfrMapName,
       "cpfrMapBackoffMinTimer": cpfrMapBackoffMinTimer,
       "cpfrMapBackoffMaxTimer": cpfrMapBackoffMaxTimer,
       "cpfrMapBackoffStepTimer": cpfrMapBackoffStepTimer,
       "cpfrMapDelayType": cpfrMapDelayType,
       "cpfrMapDelayRelativePercent": cpfrMapDelayRelativePercent,
       "cpfrMapDelayThresholdMax": cpfrMapDelayThresholdMax,
       "cpfrMapHolddownTimer": cpfrMapHolddownTimer,
       "cpfrMapPrefixForwardInterface": cpfrMapPrefixForwardInterface,
       "cpfrMapJitterThresholdMax": cpfrMapJitterThresholdMax,
       "cpfrMapLinkGroupName": cpfrMapLinkGroupName,
       "cpfrMapFallbackLinkGroupName": cpfrMapFallbackLinkGroupName,
       "cpfrMapLossType": cpfrMapLossType,
       "cpfrMapLossRelativeAvg": cpfrMapLossRelativeAvg,
       "cpfrMapLossThresholdMax": cpfrMapLossThresholdMax,
       "cpfrMapModeMonitor": cpfrMapModeMonitor,
       "cpfrMapModeRouteOpts": cpfrMapModeRouteOpts,
       "cpfrMapRouteMetricBgpLocalPref": cpfrMapRouteMetricBgpLocalPref,
       "cpfrMapRouteMetricEigrpTagCommunity": cpfrMapRouteMetricEigrpTagCommunity,
       "cpfrMapRouteMetricStaticTag": cpfrMapRouteMetricStaticTag,
       "cpfrMapModeSelectExitType": cpfrMapModeSelectExitType,
       "cpfrMapMOSThresholdMin": cpfrMapMOSThresholdMin,
       "cpfrMapMOSPercentage": cpfrMapMOSPercentage,
       "cpfrMapNextHopAddressType": cpfrMapNextHopAddressType,
       "cpfrMapNextHopAddress": cpfrMapNextHopAddress,
       "cpfrMapPeriodicTimer": cpfrMapPeriodicTimer,
       "cpfrMapActiveProbeFrequency": cpfrMapActiveProbeFrequency,
       "cpfrMapActiveProbePackets": cpfrMapActiveProbePackets,
       "cpfrMapTracerouteReporting": cpfrMapTracerouteReporting,
       "cpfrMapUnreachableType": cpfrMapUnreachableType,
       "cpfrMapUnreachableRelativeAvg": cpfrMapUnreachableRelativeAvg,
       "cpfrMapUnreachableThresholdMax": cpfrMapUnreachableThresholdMax,
       "cpfrMapRoundRobinResolver": cpfrMapRoundRobinResolver,
       "cpfrMapEventNotifCtrlType": cpfrMapEventNotifCtrlType,
       "cpfrMapEventNotifCtrlThreshold": cpfrMapEventNotifCtrlThreshold,
       "cpfrMapEventTCCount": cpfrMapEventTCCount,
       "cpfrMatchTable": cpfrMatchTable,
       "cpfrMatchEntry": cpfrMatchEntry,
       "cpfrMatchValid": cpfrMatchValid,
       "cpfrMatchAddrAccessList": cpfrMatchAddrAccessList,
       "cpfrMatchAddrPrefixList": cpfrMatchAddrPrefixList,
       "cpfrMatchAddrPrefixInside": cpfrMatchAddrPrefixInside,
       "cpfrMatchLearnMode": cpfrMatchLearnMode,
       "cpfrMatchLearnListName": cpfrMatchLearnListName,
       "cpfrMatchTCNbarListName": cpfrMatchTCNbarListName,
       "cpfrMatchTCNbarApplPfxList": cpfrMatchTCNbarApplPfxList,
       "cpfrMatchTCPfxInside": cpfrMatchTCPfxInside,
       "cpfrResolveTable": cpfrResolveTable,
       "cpfrResolveEntry": cpfrResolveEntry,
       "cpfrResolveIndex": cpfrResolveIndex,
       "cpfrResolveStorageType": cpfrResolveStorageType,
       "cpfrResolveRowStatus": cpfrResolveRowStatus,
       "cpfrResolvePriority": cpfrResolvePriority,
       "cpfrResolvePolicyType": cpfrResolvePolicyType,
       "cpfrResolveVariance": cpfrResolveVariance,
       "cpfrResolveMapIndex": cpfrResolveMapIndex,
       "cpfrResolveMapPolicyIndex": cpfrResolveMapPolicyIndex,
       "cpfrLearnTable": cpfrLearnTable,
       "cpfrLearnEntry": cpfrLearnEntry,
       "cpfrLearnAggregationType": cpfrLearnAggregationType,
       "cpfrLearnAggregationPrefixLen": cpfrLearnAggregationPrefixLen,
       "cpfrLearnMethod": cpfrLearnMethod,
       "cpfrLearnExpireType": cpfrLearnExpireType,
       "cpfrLearnExpireSessionNum": cpfrLearnExpireSessionNum,
       "cpfrLearnExpireTime": cpfrLearnExpireTime,
       "cpfrLearnMonitorPeriod": cpfrLearnMonitorPeriod,
       "cpfrLearnPeriodInterval": cpfrLearnPeriodInterval,
       "cpfrLearnPrefixesNumber": cpfrLearnPrefixesNumber,
       "cpfrLearnAggAccesslistName": cpfrLearnAggAccesslistName,
       "cpfrLearnFilterAccessListName": cpfrLearnFilterAccessListName,
       "cpfrLearnListTable": cpfrLearnListTable,
       "cpfrLearnListEntry": cpfrLearnListEntry,
       "cpfrLearnListIndex": cpfrLearnListIndex,
       "cpfrLearnListStorageType": cpfrLearnListStorageType,
       "cpfrLearnListRowStatus": cpfrLearnListRowStatus,
       "cpfrLearnListReferenceName": cpfrLearnListReferenceName,
       "cpfrLearnListSequenceNum": cpfrLearnListSequenceNum,
       "cpfrLearnListMethod": cpfrLearnListMethod,
       "cpfrLearnListAclName": cpfrLearnListAclName,
       "cpfrLearnListPfxName": cpfrLearnListPfxName,
       "cpfrLearnListPfxInside": cpfrLearnListPfxInside,
       "cpfrLearnListNbarAppl": cpfrLearnListNbarAppl,
       "cpfrLearnListFilterPfxName": cpfrLearnListFilterPfxName,
       "cpfrActiveProbeTable": cpfrActiveProbeTable,
       "cpfrActiveProbeEntry": cpfrActiveProbeEntry,
       "cpfrActiveProbeIndex": cpfrActiveProbeIndex,
       "cpfrActiveProbeStorageType": cpfrActiveProbeStorageType,
       "cpfrActiveProbeRowStatus": cpfrActiveProbeRowStatus,
       "cpfrActiveProbeType": cpfrActiveProbeType,
       "cpfrActiveProbeTargetAddressType": cpfrActiveProbeTargetAddressType,
       "cpfrActiveProbeTargetAddress": cpfrActiveProbeTargetAddress,
       "cpfrActiveProbeTargetPortNumber": cpfrActiveProbeTargetPortNumber,
       "cpfrActiveProbePfrMapIndex": cpfrActiveProbePfrMapIndex,
       "cpfrActiveProbeDscpValue": cpfrActiveProbeDscpValue,
       "cpfrActiveProbeCodecName": cpfrActiveProbeCodecName,
       "cpfrActiveProbeMapIndex": cpfrActiveProbeMapIndex,
       "cpfrActiveProbeMapPolicyIndex": cpfrActiveProbeMapPolicyIndex,
       "cpfrActiveProbeAdminStatus": cpfrActiveProbeAdminStatus,
       "cpfrActiveProbeOperStatus": cpfrActiveProbeOperStatus,
       "cpfrActiveProbeAssignedPfxAddressType": cpfrActiveProbeAssignedPfxAddressType,
       "cpfrActiveProbeAssignedPfxAddress": cpfrActiveProbeAssignedPfxAddress,
       "cpfrActiveProbeAssignedPfxLen": cpfrActiveProbeAssignedPfxLen,
       "cpfrActiveProbeMethod": cpfrActiveProbeMethod,
       "cpfrBRTable": cpfrBRTable,
       "cpfrBREntry": cpfrBREntry,
       "cpfrBRIndex": cpfrBRIndex,
       "cpfrBRStorageType": cpfrBRStorageType,
       "cpfrBRRowStatus": cpfrBRRowStatus,
       "cpfrBRAddressType": cpfrBRAddressType,
       "cpfrBRAddress": cpfrBRAddress,
       "cpfrBRKeyName": cpfrBRKeyName,
       "cpfrBROperStatus": cpfrBROperStatus,
       "cpfrBRConnStatus": cpfrBRConnStatus,
       "cpfrBRUpTime": cpfrBRUpTime,
       "cpfrBRConnFailureReason": cpfrBRConnFailureReason,
       "cpfrBRAuthFailCount": cpfrBRAuthFailCount,
       "cpfrExitTable": cpfrExitTable,
       "cpfrExitEntry": cpfrExitEntry,
       "cpfrExitIndex": cpfrExitIndex,
       "cpfrExitStorageType": cpfrExitStorageType,
       "cpfrExitRowStatus": cpfrExitRowStatus,
       "cpfrExitName": cpfrExitName,
       "cpfrExitType": cpfrExitType,
       "cpfrDowngradeBgpCommunity": cpfrDowngradeBgpCommunity,
       "cpfrExitMaxUtilRxType": cpfrExitMaxUtilRxType,
       "cpfrExitMaxUtilRxAbsolute": cpfrExitMaxUtilRxAbsolute,
       "cpfrExitMaxUtilRxPercentage": cpfrExitMaxUtilRxPercentage,
       "cpfrExitMaxUtilTxType": cpfrExitMaxUtilTxType,
       "cpfrExitMaxUtilTxAbsolute": cpfrExitMaxUtilTxAbsolute,
       "cpfrExitMaxUtilTxPercentage": cpfrExitMaxUtilTxPercentage,
       "cpfrExitCostCalcMethod": cpfrExitCostCalcMethod,
       "cpfrExitCostDiscard": cpfrExitCostDiscard,
       "cpfrExitCostDiscardType": cpfrExitCostDiscardType,
       "cpfrExitCostDiscardAbsolute": cpfrExitCostDiscardAbsolute,
       "cpfrExitCostDiscardPercent": cpfrExitCostDiscardPercent,
       "cpfrExitCostEndDayOfMonth": cpfrExitCostEndDayOfMonth,
       "cpfrExitCostEndOffsetType": cpfrExitCostEndOffsetType,
       "cpfrExitCostEndOffset": cpfrExitCostEndOffset,
       "cpfrExitCostFixedFeeCost": cpfrExitCostFixedFeeCost,
       "cpfrExitCostNickName": cpfrExitCostNickName,
       "cpfrExitCostSamplingPeriod": cpfrExitCostSamplingPeriod,
       "cpfrExitCostRollupPeriod": cpfrExitCostRollupPeriod,
       "cpfrExitCostSummerTimeStart": cpfrExitCostSummerTimeStart,
       "cpfrExitCostSummerTimeOffset": cpfrExitCostSummerTimeOffset,
       "cpfrExitCostSummerTimeEnd": cpfrExitCostSummerTimeEnd,
       "cpfrExitCapacity": cpfrExitCapacity,
       "cpfrExitRxBandwidth": cpfrExitRxBandwidth,
       "cpfrExitTxBandwidth": cpfrExitTxBandwidth,
       "cpfrExitTxLoad": cpfrExitTxLoad,
       "cpfrExitRxLoad": cpfrExitRxLoad,
       "cpfrExitNickName": cpfrExitNickName,
       "cpfrExitCost1": cpfrExitCost1,
       "cpfrExitSustainedUtil1": cpfrExitSustainedUtil1,
       "cpfrExitCost2": cpfrExitCost2,
       "cpfrExitSustainedUtil2": cpfrExitSustainedUtil2,
       "cpfrExitCost3": cpfrExitCost3,
       "cpfrExitSustainedUtil3": cpfrExitSustainedUtil3,
       "cpfrExitRollupTotal": cpfrExitRollupTotal,
       "cpfrExitRollupDiscard": cpfrExitRollupDiscard,
       "cpfrExitRollupLeft": cpfrExitRollupLeft,
       "cpfrExitRollupCollected": cpfrExitRollupCollected,
       "cpfrExitRollupMomTgtUtil": cpfrExitRollupMomTgtUtil,
       "cpfrExitRollupStartingTgtUtil": cpfrExitRollupStartingTgtUtil,
       "cpfrExitRollupCurrentTgtUtil": cpfrExitRollupCurrentTgtUtil,
       "cpfrExitRollupCumRxBytes": cpfrExitRollupCumRxBytes,
       "cpfrExitRollupCumTxBytes": cpfrExitRollupCumTxBytes,
       "cpfrExitRollupTimeRemain": cpfrExitRollupTimeRemain,
       "cpfrExitOperStatus": cpfrExitOperStatus,
       "cpfrExitRsvpBandwidthPool": cpfrExitRsvpBandwidthPool,
       "cpfrExitCostTierTable": cpfrExitCostTierTable,
       "cpfrExitCostTierEntry": cpfrExitCostTierEntry,
       "cpfrExitCostTierIndex": cpfrExitCostTierIndex,
       "cpfrExitCostTierStorageType": cpfrExitCostTierStorageType,
       "cpfrExitCostTierRowStatus": cpfrExitCostTierRowStatus,
       "cpfrExitCostTierFee": cpfrExitCostTierFee,
       "cpfrTrafficClassTable": cpfrTrafficClassTable,
       "cpfrTrafficClassEntry": cpfrTrafficClassEntry,
       "cpfrTrafficClassIndex": cpfrTrafficClassIndex,
       "cpfrTCBRIndex": cpfrTCBRIndex,
       "cpfrTCBRExitIndex": cpfrTCBRExitIndex,
       "cpfrTCMapIndex": cpfrTCMapIndex,
       "cpfrTCMapPolicyIndex": cpfrTCMapPolicyIndex,
       "cpfrTrafficClassValid": cpfrTrafficClassValid,
       "cpfrTCSrcPrefixType": cpfrTCSrcPrefixType,
       "cpfrTCSrcPrefix": cpfrTCSrcPrefix,
       "cpfrTCSrcPrefixLen": cpfrTCSrcPrefixLen,
       "cpfrTCSrcMinPort": cpfrTCSrcMinPort,
       "cpfrTCSrcMaxPort": cpfrTCSrcMaxPort,
       "cpfrTCDstPrefixType": cpfrTCDstPrefixType,
       "cpfrTCDstPrefix": cpfrTCDstPrefix,
       "cpfrTCDstPrefixLen": cpfrTCDstPrefixLen,
       "cpfrTCDstMinPort": cpfrTCDstMinPort,
       "cpfrTCDstMaxPort": cpfrTCDstMaxPort,
       "cpfrTCDscpValue": cpfrTCDscpValue,
       "cpfrTCProtocol": cpfrTCProtocol,
       "cpfrTCNbarApplication": cpfrTCNbarApplication,
       "cpfrTrafficClassStatusTable": cpfrTrafficClassStatusTable,
       "cpfrTrafficClassStatusEntry": cpfrTrafficClassStatusEntry,
       "cpfrTCStatus": cpfrTCStatus,
       "cpfrTCSType": cpfrTCSType,
       "cpfrTCSLearnListIndex": cpfrTCSLearnListIndex,
       "cpfrTCSTimeOnCurrExit": cpfrTCSTimeOnCurrExit,
       "cpfrTCSControlState": cpfrTCSControlState,
       "cpfrTCSControlBy": cpfrTCSControlBy,
       "cpfrTCSTimeRemainCurrState": cpfrTCSTimeRemainCurrState,
       "cpfrTCSLastOOPEventTime": cpfrTCSLastOOPEventTime,
       "cpfrTCSLastOOPReason": cpfrTCSLastOOPReason,
       "cpfrTCSLastRouteChangeEvent": cpfrTCSLastRouteChangeEvent,
       "cpfrTCSLastRouteChangeReason": cpfrTCSLastRouteChangeReason,
       "cpfrTrafficClassMetricTable": cpfrTrafficClassMetricTable,
       "cpfrTrafficClassMetricEntry": cpfrTrafficClassMetricEntry,
       "cpfrTCMLastUpdateTime": cpfrTCMLastUpdateTime,
       "cpfrTCMAge": cpfrTCMAge,
       "cpfrTCMetricsValid": cpfrTCMetricsValid,
       "cpfrTCMActiveSTJitterAvg": cpfrTCMActiveSTJitterAvg,
       "cpfrTCMMOSPercentage": cpfrTCMMOSPercentage,
       "cpfrTCMAttempts": cpfrTCMAttempts,
       "cpfrTCMPackets": cpfrTCMPackets,
       "cpfrTCMPassiveSTUnreachableAvg": cpfrTCMPassiveSTUnreachableAvg,
       "cpfrTCMPassiveSTDelayAvg": cpfrTCMPassiveSTDelayAvg,
       "cpfrTCMPassiveSTLossAvg": cpfrTCMPassiveSTLossAvg,
       "cpfrTCMActiveSTUnreachableAvg": cpfrTCMActiveSTUnreachableAvg,
       "cpfrTCMActiveSTDelayAvg": cpfrTCMActiveSTDelayAvg,
       "cpfrTCMPassiveLTUnreachableAvg": cpfrTCMPassiveLTUnreachableAvg,
       "cpfrTCMPassiveLTDelayAvg": cpfrTCMPassiveLTDelayAvg,
       "cpfrTCMPassiveLTLossAvg": cpfrTCMPassiveLTLossAvg,
       "cpfrTCMActiveLTUnreachableAvg": cpfrTCMActiveLTUnreachableAvg,
       "cpfrTCMActiveLTDelayAvg": cpfrTCMActiveLTDelayAvg,
       "cpfrLinkGroupExitTable": cpfrLinkGroupExitTable,
       "cpfrLinkGroupExitEntry": cpfrLinkGroupExitEntry,
       "cpfrLinkGroupName": cpfrLinkGroupName,
       "cpfrLinkGroupIndex": cpfrLinkGroupIndex,
       "cpfrLinkGroupStorageType": cpfrLinkGroupStorageType,
       "cpfrLinkGroupRowStatus": cpfrLinkGroupRowStatus,
       "cpfrLinkGroupBRIndex": cpfrLinkGroupBRIndex,
       "cpfrLinkGroupExitIndex": cpfrLinkGroupExitIndex,
       "cpfrLinkGroupType": cpfrLinkGroupType,
       "cpfrNbarApplListTable": cpfrNbarApplListTable,
       "cpfrNbarApplListEntry": cpfrNbarApplListEntry,
       "cpfrNbarApplListName": cpfrNbarApplListName,
       "cpfrNbarApplIndex": cpfrNbarApplIndex,
       "cpfrNbarApplListStorageType": cpfrNbarApplListStorageType,
       "cpfrNbarApplListRowStatus": cpfrNbarApplListRowStatus,
       "cpfrNbarApplPdIndex": cpfrNbarApplPdIndex,
       "ciscoPfrMIBConform": ciscoPfrMIBConform,
       "ciscoPfrMIBCompliances": ciscoPfrMIBCompliances,
       "ciscoPfrMIBCompliance": ciscoPfrMIBCompliance,
       "ciscoPfrMIBComplianceRev1": ciscoPfrMIBComplianceRev1,
       "ciscoPfrMIBGroups": ciscoPfrMIBGroups,
       "cpfrMasterControllerGroup": cpfrMasterControllerGroup,
       "cpfrBorderRouterGroup": cpfrBorderRouterGroup,
       "cpfrTrafficClassGroup": cpfrTrafficClassGroup,
       "cpfrMasterControllerGroupRev1": cpfrMasterControllerGroupRev1,
       "cpfrBorderRouterGroupRev1": cpfrBorderRouterGroupRev1,
       "cpfrMCNotificationGroup": cpfrMCNotificationGroup}
)
