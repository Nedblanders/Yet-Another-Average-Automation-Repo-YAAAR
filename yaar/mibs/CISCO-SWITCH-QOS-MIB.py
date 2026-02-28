# SNMP MIB module (CISCO-SWITCH-QOS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SWITCH-QOS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:07:31 2026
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

(Percent,
 QosLayer2Cos) = mibBuilder.importSymbols(
    "CISCO-QOS-PIB-MIB",
    "Percent",
    "QosLayer2Cos")

(QosIpPrecedence,
 QosMplsExpValue,
 QosMutationMapName,
 QosMutationMapNameOrEmpty,
 QosPolicerType,
 QosQueueNumber,
 QosThresholdNumber) = mibBuilder.importSymbols(
    "CISCO-QOS-TC-MIB",
    "QosIpPrecedence",
    "QosMplsExpValue",
    "QosMutationMapName",
    "QosMutationMapNameOrEmpty",
    "QosPolicerType",
    "QosQueueNumber",
    "QosThresholdNumber")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(Dscp,) = mibBuilder.importSymbols(
    "DIFFSERV-DSCP-TC",
    "Dscp")

(IfDirection,) = mibBuilder.importSymbols(
    "DIFFSERV-MIB",
    "IfDirection")

(entPhysicalIndex,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex")

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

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
 RowStatus,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoSwitchQosMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 580)
)
if mibBuilder.loadTexts:
    ciscoSwitchQosMIB.setRevisions(
        ("2016-06-30 00:00",
         "2014-09-19 00:00",
         "2013-09-26 00:00",
         "2013-04-22 00:00",
         "2010-11-17 00:00",
         "2009-07-20 00:00",
         "2009-02-23 00:00",
         "2006-11-20 00:00",
         "2006-09-18 00:00")
    )
if mibBuilder.loadTexts:
    ciscoSwitchQosMIB.setLastUpdated("201606300000Z")
if mibBuilder.loadTexts:
    ciscoSwitchQosMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSwitchQosMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoSwitchQosMIB.setDescription("This MIB module extends the CISCO-CLASS-BASED-QOS-MIB by defining configuration and statistics information specific to the quality of service (QoS) features of Layer2/3 switch functionality implemented in Cisco devices. It is applicable to a device which is fully within a single QoS domain, although one or more boundaries with other QoS domains can be immediately adjacent to this device. Configuration information available through this MIB includes: + Mappings between CoS, IP Precedence, MPLS-EXP value to DSCP value and vice versa for classification purpose. + Device level QoS configuration for DSCP rewrite, policing of ACL-redirected traffic, QoS port-queueing mode, statistics collection for policy that sets a trust state. + CoS, MPLS-EXP and DSCP mutation map name and mappings. These mutations can be configured so that they change the content of packets which cross QoS boundaries, either as they enter or leave this device. + Interface QoS configuration such as default CoS value, trust state, packet assignment to queue and threshold based on CoS or DSCP value, drop algorithm and corresponding parameters, queue scheduling parameter such as WRR (Weighted Round Robin) weights, queue size allocation weight. Statistics available through this MIB includes: + Per module Multi-Layer Switching QoS statistics. + Per interface QoS queueing statistics. The following terms are used throughout this MIB: DSCP (Differentiated Services Code Point) is the six most significant bits of the ToS field in a IP packet header. DSCP Mutation: when a packet is being forwarded across an IP network, the previous hop(s) and the following hop(s) of a device may reside in a different QoS domain. A QoS domain refers to the set of QoS rules and conventions adopted by an administrative entity. For instance, a set of DSCP values may have a different meaning in different domains. DSCP mutation allows a DSCP set to be mutated or transformed in order to maintain semantic compatibility between adjacent domains. The mutation is done via mapping tables which maps the old DSCP value from one domain to a new DSCP value in the other domain. DSCP Mutation is applied to egress traffic. IP precedence is the three most significant bits of the ToS field in a IP packet header. CoS (Class of Service) is the three bits in the layer 2 header that indicates user priority value assigned to this packet. Trust state is a parameter configured at an interface to specify which QoS markings in packets arriving at that interface are acceptable as-is, rather than needing to be ignored/overwritten due to an 'untrusted' source or previous hop. BPDU (Bridge Protocol Data Unit) is used by bridges in a network to exchange information regarding their status. The Spanning Tree Protocol uses the BPDU information to elect the root switch and root port for the switched network. MPLS-EXP: MPLS experimental field in MPLS label. MTU: Maximum Transmission Unit.")


# Types definitions


# TEXTUAL-CONVENTIONS



class QosStatsType(TextualConvention, Integer32):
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
              20)
        )
    )
    namedValues = NamedValues(
        *(("ucastSentPkts", 1),
          ("ucastSentBytes", 2),
          ("mcastSentPkts", 3),
          ("mcastSentBytes", 4),
          ("ucastDroppedPkts", 5),
          ("ucastDroppedBytes", 6),
          ("mcastDroppedPkts", 7),
          ("mcastDroppedBytes", 8),
          ("sentPkts", 9),
          ("receivedPkts", 10),
          ("droppedIngressPkts", 11),
          ("ucastSentXbarPkts", 12),
          ("ucastRecvXbarPkts", 13),
          ("mcastSentXbarPkts", 14),
          ("mcastRecvXbarPkts", 15),
          ("ucastSentOobfcPkts", 16),
          ("ucastSentOobfcBytes", 17),
          ("ucastDroppedOobfcPkts", 18),
          ("ucastDroppedOobfcBytes", 19),
          ("ucastWatchdogDroppedPkts", 20))
    )

    if mibBuilder.loadTexts:
        description = "An integer indicating a specific statistics. ucastSentPkts(1): Unicast packets sent ucastSentBytes(2): Unicast bytes sent mcastSentPkts(3): Multicast packets sent mcastSentBytes(4): Multicast bytes sent ucastDroppedPkts(5): Unicast packets dropped ucastDroppedBytes(6): Unicast bytes dropped mcastDroppedPkts(7): Multicast packets dropped mcastDroppedBytes(8): Multicast bytes dropped sentPkts(9): Packets sent receivedPkts(10): Packets received droppedIngressPkts(11): Packets discarded on ingress ucastSentXbarPkts(12): Unicast packets sent to the cross-bar ucastRecvXbarPkts(13): Unicast packets received from the cross-bar mcastSentXbarPkts(14): Multicast packets sent to the cross-bar mcastRecvXbarPkts(15): Multicast packets received from the cross-bar ucastSentOobfcPkts(16): Unicast packets sent on OOBFC ucastSentOobfcBytes(17): Unicast bytes sent on OOBFC ucastDroppedOobfcPkts(18): Unicast packets dropped on OOBFC ucastDroppedOobfcBytes(19): Unicast bytes dropped on OOBFC ucastWatchdogDroppedPkts(20): Unicast packets dropped after watchdog triggered"


# MIB Managed Objects in the order of their OIDs

_CiscoSwitchQosMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoSwitchQosMIBNotifs = _CiscoSwitchQosMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 0)
)
_CiscoSwitchQosMIBObjects_ObjectIdentity = ObjectIdentity
ciscoSwitchQosMIBObjects = _CiscoSwitchQosMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1)
)
_CsqGlobals_ObjectIdentity = ObjectIdentity
csqGlobals = _CsqGlobals_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 1)
)
_CsqDscpRewriteEnable_Type = TruthValue
_CsqDscpRewriteEnable_Object = MibScalar
csqDscpRewriteEnable = _CsqDscpRewriteEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 1, 1),
    _CsqDscpRewriteEnable_Type()
)
csqDscpRewriteEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqDscpRewriteEnable.setStatus("current")
if mibBuilder.loadTexts:
    csqDscpRewriteEnable.setDescription("This object specifies whether DSCP rewrite is enabled at a device-level of granularity, i.e., 'true' = enabled and 'false' = disabled. If no other objects specify whether DSCP rewrite is enabled at any different level of granularity, then this object's value is not subject to any modifiers. However, some devices might support other object(s) which specify whether DSCP rewrite is enabled at different level(s) of granularity. For such devices, the value of this object takes precedence over the values of such other object(s) when the value of this object is 'false'; in contrast, when the value of this object is 'true', the values of such other objects take precedence over the value of this object. if 'true', all outgoing packets will have their DSCP value rewritten based on the result of classification, policing or DSCP mutation configured in the device. if 'false', all outgoing packets will have their DSCP values unchanged from they arrived.")
_CsqPoliceRedirectedTrafficEnable_Type = TruthValue
_CsqPoliceRedirectedTrafficEnable_Object = MibScalar
csqPoliceRedirectedTrafficEnable = _CsqPoliceRedirectedTrafficEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 1, 2),
    _CsqPoliceRedirectedTrafficEnable_Type()
)
csqPoliceRedirectedTrafficEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqPoliceRedirectedTrafficEnable.setStatus("current")
if mibBuilder.loadTexts:
    csqPoliceRedirectedTrafficEnable.setDescription("This object specifies whether ACL-redirected traffic policing is enabled at a device-level of granularity, i.e., 'true' = enabled and 'false' = disabled. If no other objects specify whether ACL-redirected traffic is enabled at any different level of granularity, then this object's value is not subject to any modifiers. However, some devices might support other object(s) which specify whether ACL-redirected traffic policing is enabled at different level(s) of granularity. For such devices, the value of this object takes precedence over the values of such other object(s) when the value of this object is 'false'; in contrast, when the value of this object is 'true', the values of such other objects take precedence over the value of this object. if 'true', ACL-redirected traffic is subject to policing. if 'false', ACL-redirected traffic is not policed.")
_CsqPortQueueingModeEnable_Type = TruthValue
_CsqPortQueueingModeEnable_Object = MibScalar
csqPortQueueingModeEnable = _CsqPortQueueingModeEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 1, 3),
    _CsqPortQueueingModeEnable_Type()
)
csqPortQueueingModeEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqPortQueueingModeEnable.setStatus("current")
if mibBuilder.loadTexts:
    csqPortQueueingModeEnable.setDescription("This object specifies whether port-queueing mode is enabled at a device-level of granularity, i.e., 'true' = enabled and 'false' = disabled. If no other objects specify whether port-queueing mode is enabled at any different level of granularity, then this object's value is not subject to any modifiers. However, some devices might support other object(s) which specify whether port-queueing mode is enabled at different level(s) of granularity. For such devices, the value of this object takes precedence over the values of such other object(s) when the value of this object is 'false'; in contrast, when the value of this object is 'true', the values of such other objects take precedence over the value of this object. if 'true', port-queueing mode is enabled. In port-queueing mode, marking and policing is disabled. All queueing on receiving and transmitting is based on QoS tag in the incoming packet. For 802.1Q or ISL-encapsulated packets, queueing is based on the CoS value. Otherwise, queueing is based on the default interface CoS value denoted by csqIfDefaultCos object. if 'false', port-queueing mode is disabled.")
_CsqMarkingStatisticsEnable_Type = TruthValue
_CsqMarkingStatisticsEnable_Object = MibScalar
csqMarkingStatisticsEnable = _CsqMarkingStatisticsEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 1, 4),
    _CsqMarkingStatisticsEnable_Type()
)
csqMarkingStatisticsEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqMarkingStatisticsEnable.setStatus("current")
if mibBuilder.loadTexts:
    csqMarkingStatisticsEnable.setDescription("This object specifies whether statistics collection for policy that sets a trust state is enabled at a device-level of granularity, i.e., 'true' = enabled and 'false' = disabled. If no other objects specify whether statistics collection for policy that sets a trust state is enabled at any different level of granularity, then this object's value is not subject to any modifiers. However, some devices might support other object(s) which specify whether statistics collection for policy that sets a trust state is enabled at different level(s) of granularity. For such devices, the value of this object takes precedence over the values of such other object(s) when the value of this object is 'false'; in contrast, when the value of this object is 'true', the values of such other objects take precedence over the value of this object. if 'true', statistics collection is enabled. if 'false', statistics collection is disabled.")
_CsqTenGOnlyMode_Type = TruthValue
_CsqTenGOnlyMode_Object = MibScalar
csqTenGOnlyMode = _CsqTenGOnlyMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 1, 5),
    _CsqTenGOnlyMode_Type()
)
csqTenGOnlyMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqTenGOnlyMode.setStatus("current")
if mibBuilder.loadTexts:
    csqTenGOnlyMode.setDescription("This object specifies whether only 10-Gigabit Ethernet uplink interfaces are used exclusively. 'true' indicates that only the 10-Gigabit Ethernet uplink interfaces are used. The other uplink interfaces which are not of 10-Gigabit capacity will be in administratively down state. 'false' indicates otherwise.")
_CsqServicePoolCellSize_Type = Unsigned32
_CsqServicePoolCellSize_Object = MibScalar
csqServicePoolCellSize = _CsqServicePoolCellSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 1, 6),
    _CsqServicePoolCellSize_Type()
)
csqServicePoolCellSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqServicePoolCellSize.setStatus("current")
if mibBuilder.loadTexts:
    csqServicePoolCellSize.setDescription("This object indicates the number of bytes for a service pool cell.")
_CsqMappings_ObjectIdentity = ObjectIdentity
csqMappings = _CsqMappings_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 2)
)
_CsqCosToDscpTable_Object = MibTable
csqCosToDscpTable = _CsqCosToDscpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 2, 1)
)
if mibBuilder.loadTexts:
    csqCosToDscpTable.setStatus("current")
if mibBuilder.loadTexts:
    csqCosToDscpTable.setDescription("This table contains the mapping of CoS values to DSCP values. This mapping table consist of eight CoS values (0 through 7) and their corresponding DSCP values. The mapping given by this table is used for all packets received on an interface if and only if that interface has a trust state, as given by the value of csqIfTrustState for the interface, of 'trustCoS'.")
_CsqCosToDscpEntry_Object = MibTableRow
csqCosToDscpEntry = _CsqCosToDscpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 2, 1, 1)
)
csqCosToDscpEntry.setIndexNames(
    (0, "CISCO-SWITCH-QOS-MIB", "csqCosToDscpCos"),
)
if mibBuilder.loadTexts:
    csqCosToDscpEntry.setStatus("current")
if mibBuilder.loadTexts:
    csqCosToDscpEntry.setDescription("Each row contains the mapping from a CoS value to a DSCP value.")
_CsqCosToDscpCos_Type = QosLayer2Cos
_CsqCosToDscpCos_Object = MibTableColumn
csqCosToDscpCos = _CsqCosToDscpCos_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 2, 1, 1, 1),
    _CsqCosToDscpCos_Type()
)
csqCosToDscpCos.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csqCosToDscpCos.setStatus("current")
if mibBuilder.loadTexts:
    csqCosToDscpCos.setDescription("The CoS value being mapped to the DSCP value.")
_CsqCosToDscpDscp_Type = Dscp
_CsqCosToDscpDscp_Object = MibTableColumn
csqCosToDscpDscp = _CsqCosToDscpDscp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 2, 1, 1, 2),
    _CsqCosToDscpDscp_Type()
)
csqCosToDscpDscp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqCosToDscpDscp.setStatus("current")
if mibBuilder.loadTexts:
    csqCosToDscpDscp.setDescription("The DSCP value which the CoS value maps to.")
_CsqIpPrecToDscpTable_Object = MibTable
csqIpPrecToDscpTable = _CsqIpPrecToDscpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 2, 2)
)
if mibBuilder.loadTexts:
    csqIpPrecToDscpTable.setStatus("current")
if mibBuilder.loadTexts:
    csqIpPrecToDscpTable.setDescription("This table contains the mapping of IP Precedence to DSCP. This mapping table consist of eight IpPrecedence values (0 through 7) and their corresponding DSCP values. The mapping given by this table is used for all packets received on an interface if and only if that interface has a trust state, as given by the value of csqIfTrustState for the interface, of 'trustIpPrec'.")
_CsqIpPrecToDscpEntry_Object = MibTableRow
csqIpPrecToDscpEntry = _CsqIpPrecToDscpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 2, 2, 1)
)
csqIpPrecToDscpEntry.setIndexNames(
    (0, "CISCO-SWITCH-QOS-MIB", "csqIpPrecToDscpIpPrec"),
)
if mibBuilder.loadTexts:
    csqIpPrecToDscpEntry.setStatus("current")
if mibBuilder.loadTexts:
    csqIpPrecToDscpEntry.setDescription("Each row contains the mapping from an IP Precedence value to a DSCP value.")
_CsqIpPrecToDscpIpPrec_Type = QosIpPrecedence
_CsqIpPrecToDscpIpPrec_Object = MibTableColumn
csqIpPrecToDscpIpPrec = _CsqIpPrecToDscpIpPrec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 2, 2, 1, 1),
    _CsqIpPrecToDscpIpPrec_Type()
)
csqIpPrecToDscpIpPrec.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csqIpPrecToDscpIpPrec.setStatus("current")
if mibBuilder.loadTexts:
    csqIpPrecToDscpIpPrec.setDescription("The IP Precedence value being mapped to the DSCP value.")
_CsqIpPrecToDscpDscp_Type = Dscp
_CsqIpPrecToDscpDscp_Object = MibTableColumn
csqIpPrecToDscpDscp = _CsqIpPrecToDscpDscp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 2, 2, 1, 2),
    _CsqIpPrecToDscpDscp_Type()
)
csqIpPrecToDscpDscp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqIpPrecToDscpDscp.setStatus("current")
if mibBuilder.loadTexts:
    csqIpPrecToDscpDscp.setDescription("The DSCP value which the IP Precedence value maps to.")
_CsqExpToDscpTable_Object = MibTable
csqExpToDscpTable = _CsqExpToDscpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 2, 3)
)
if mibBuilder.loadTexts:
    csqExpToDscpTable.setStatus("current")
if mibBuilder.loadTexts:
    csqExpToDscpTable.setDescription("This table contains the mapping of MPLS-EXP values to DSCP values. This mapping table consist of eight MPLS-EXP values (0 through 7) and their corresponding DSCP values.")
_CsqExpToDscpEntry_Object = MibTableRow
csqExpToDscpEntry = _CsqExpToDscpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 2, 3, 1)
)
csqExpToDscpEntry.setIndexNames(
    (0, "CISCO-SWITCH-QOS-MIB", "csqExpToDscpExp"),
)
if mibBuilder.loadTexts:
    csqExpToDscpEntry.setStatus("current")
if mibBuilder.loadTexts:
    csqExpToDscpEntry.setDescription("Each row contains the mapping from a EXP value to a DSCP value.")
_CsqExpToDscpExp_Type = QosMplsExpValue
_CsqExpToDscpExp_Object = MibTableColumn
csqExpToDscpExp = _CsqExpToDscpExp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 2, 3, 1, 1),
    _CsqExpToDscpExp_Type()
)
csqExpToDscpExp.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csqExpToDscpExp.setStatus("current")
if mibBuilder.loadTexts:
    csqExpToDscpExp.setDescription("The EXP value being mapped to the DSCP value.")
_CsqExpToDscpDscp_Type = Dscp
_CsqExpToDscpDscp_Object = MibTableColumn
csqExpToDscpDscp = _CsqExpToDscpDscp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 2, 3, 1, 2),
    _CsqExpToDscpDscp_Type()
)
csqExpToDscpDscp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqExpToDscpDscp.setStatus("current")
if mibBuilder.loadTexts:
    csqExpToDscpDscp.setDescription("The DSCP value which the EXP value maps to.")
_CsqDscpMappingTable_Object = MibTable
csqDscpMappingTable = _CsqDscpMappingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 2, 4)
)
if mibBuilder.loadTexts:
    csqDscpMappingTable.setStatus("current")
if mibBuilder.loadTexts:
    csqDscpMappingTable.setDescription("This table always has 64 entries, one for each DSCP value. The table contains four mappings from the DSCP value assigned to a packet. One mapping is to the egress CoS to be stored in the layer-2 frame headers for output on 802.1Q or ISL interfaces. Another mapping is to the EXP value to be stored in MPLS label. The other two mappings are to the remarked (or 'marked down') DSCP values which are used when a policer requires that a packet's DSCP value to be modified. Of these two mappings, one is for a normal burst, and the other is for maximum burst.")
_CsqDscpMappingEntry_Object = MibTableRow
csqDscpMappingEntry = _CsqDscpMappingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 2, 4, 1)
)
csqDscpMappingEntry.setIndexNames(
    (0, "CISCO-SWITCH-QOS-MIB", "csqDscpMappingDscp"),
)
if mibBuilder.loadTexts:
    csqDscpMappingEntry.setStatus("current")
if mibBuilder.loadTexts:
    csqDscpMappingEntry.setDescription("Each row contains the mapping from DSCP value to CoS value, MPLS-EXP value and policed DSCP.")
_CsqDscpMappingDscp_Type = Dscp
_CsqDscpMappingDscp_Object = MibTableColumn
csqDscpMappingDscp = _CsqDscpMappingDscp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 2, 4, 1, 1),
    _CsqDscpMappingDscp_Type()
)
csqDscpMappingDscp.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csqDscpMappingDscp.setStatus("current")
if mibBuilder.loadTexts:
    csqDscpMappingDscp.setDescription("The DSCP value being mapped to the CoS, EXP and policed DSCP value.")
_CsqDscpMappingCos_Type = QosLayer2Cos
_CsqDscpMappingCos_Object = MibTableColumn
csqDscpMappingCos = _CsqDscpMappingCos_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 2, 4, 1, 2),
    _CsqDscpMappingCos_Type()
)
csqDscpMappingCos.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqDscpMappingCos.setStatus("current")
if mibBuilder.loadTexts:
    csqDscpMappingCos.setDescription("The CoS value which the DSCP values maps to.")
_CsqDscpMappingExp_Type = QosMplsExpValue
_CsqDscpMappingExp_Object = MibTableColumn
csqDscpMappingExp = _CsqDscpMappingExp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 2, 4, 1, 3),
    _CsqDscpMappingExp_Type()
)
csqDscpMappingExp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqDscpMappingExp.setStatus("current")
if mibBuilder.loadTexts:
    csqDscpMappingExp.setDescription("The MPLS-EXP value which the DSCP values maps to.")
_CsqDscpMappingNormalBurstDscp_Type = Dscp
_CsqDscpMappingNormalBurstDscp_Object = MibTableColumn
csqDscpMappingNormalBurstDscp = _CsqDscpMappingNormalBurstDscp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 2, 4, 1, 4),
    _CsqDscpMappingNormalBurstDscp_Type()
)
csqDscpMappingNormalBurstDscp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqDscpMappingNormalBurstDscp.setStatus("current")
if mibBuilder.loadTexts:
    csqDscpMappingNormalBurstDscp.setDescription("The normal burst policed DSCP value which the DSCP values maps to.")
_CsqDscpMappingMaxBurstDscp_Type = Dscp
_CsqDscpMappingMaxBurstDscp_Object = MibTableColumn
csqDscpMappingMaxBurstDscp = _CsqDscpMappingMaxBurstDscp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 2, 4, 1, 5),
    _CsqDscpMappingMaxBurstDscp_Type()
)
csqDscpMappingMaxBurstDscp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqDscpMappingMaxBurstDscp.setStatus("current")
if mibBuilder.loadTexts:
    csqDscpMappingMaxBurstDscp.setDescription("The maximum burst policed DSCP value which the DSCP values maps to.")
_CsqMutations_ObjectIdentity = ObjectIdentity
csqMutations = _CsqMutations_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 3)
)
_CsqMaxCosMutationMap_Type = Unsigned32
_CsqMaxCosMutationMap_Object = MibScalar
csqMaxCosMutationMap = _CsqMaxCosMutationMap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 3, 1),
    _CsqMaxCosMutationMap_Type()
)
csqMaxCosMutationMap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqMaxCosMutationMap.setStatus("current")
if mibBuilder.loadTexts:
    csqMaxCosMutationMap.setDescription("The maximum number of CoS mutation map that can be supported in the device.")
_CsqCosMutationTable_Object = MibTable
csqCosMutationTable = _CsqCosMutationTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 3, 2)
)
if mibBuilder.loadTexts:
    csqCosMutationTable.setStatus("current")
if mibBuilder.loadTexts:
    csqCosMutationTable.setDescription("This table indicates CoS mutation maps in the device.")
_CsqCosMutationEntry_Object = MibTableRow
csqCosMutationEntry = _CsqCosMutationEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 3, 2, 1)
)
csqCosMutationEntry.setIndexNames(
    (1, "CISCO-SWITCH-QOS-MIB", "csqCosMutationMapName"),
)
if mibBuilder.loadTexts:
    csqCosMutationEntry.setStatus("current")
if mibBuilder.loadTexts:
    csqCosMutationEntry.setDescription("Each row contains the status of this instance. A row instance can be created or removed by setting the appropriate value of its RowStatus object. Once the number of entries in this table reaches the maximum number of CoS mutation map supported in the device denoted by csqMaxCosMutationMap object, user must delete an existing entry in this table in order to create a new entry.")
_CsqCosMutationMapName_Type = QosMutationMapName
_CsqCosMutationMapName_Object = MibTableColumn
csqCosMutationMapName = _CsqCosMutationMapName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 3, 2, 1, 1),
    _CsqCosMutationMapName_Type()
)
csqCosMutationMapName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csqCosMutationMapName.setStatus("current")
if mibBuilder.loadTexts:
    csqCosMutationMapName.setDescription("The name of the CoS mutation map.")
_CsqCosMutationRowStatus_Type = RowStatus
_CsqCosMutationRowStatus_Object = MibTableColumn
csqCosMutationRowStatus = _CsqCosMutationRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 3, 2, 1, 2),
    _CsqCosMutationRowStatus_Type()
)
csqCosMutationRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csqCosMutationRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    csqCosMutationRowStatus.setDescription("This object is used to manage the creation and deletion of rows in this table.")
_CsqCosMutationMappingTable_Object = MibTable
csqCosMutationMappingTable = _CsqCosMutationMappingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 3, 3)
)
if mibBuilder.loadTexts:
    csqCosMutationMappingTable.setStatus("current")
if mibBuilder.loadTexts:
    csqCosMutationMappingTable.setDescription("This table provides management information for CoS mutation mapping. CoS mutation is applied to ingress traffic. This mutation occurs before the CoS to DSCP mapping for applicable traffic as specified in csqCosToDscpTable.")
_CsqCosMutationMappingEntry_Object = MibTableRow
csqCosMutationMappingEntry = _CsqCosMutationMappingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 3, 3, 1)
)
csqCosMutationMappingEntry.setIndexNames(
    (0, "CISCO-SWITCH-QOS-MIB", "csqCosMutationMapName"),
    (0, "CISCO-SWITCH-QOS-MIB", "csqCosMutationFromCos"),
)
if mibBuilder.loadTexts:
    csqCosMutationMappingEntry.setStatus("current")
if mibBuilder.loadTexts:
    csqCosMutationMappingEntry.setDescription("Each row contains the mapping from a CoS value to another CoS value. When the entry for csqCosMutationMapName in the csqCosMutationTable is created, corresponding entries in this table are initialized with a default mapping which is the identity function. When the entry for csqCosMutationMapName in the csqCosMutationTable is removed, corresponding entries in this table will also be deleted.")
_CsqCosMutationFromCos_Type = QosLayer2Cos
_CsqCosMutationFromCos_Object = MibTableColumn
csqCosMutationFromCos = _CsqCosMutationFromCos_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 3, 3, 1, 1),
    _CsqCosMutationFromCos_Type()
)
csqCosMutationFromCos.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csqCosMutationFromCos.setStatus("current")
if mibBuilder.loadTexts:
    csqCosMutationFromCos.setDescription("The input CoS value being mapped to the output CoS value in this mutation map.")
_CsqCosMutationToCos_Type = QosLayer2Cos
_CsqCosMutationToCos_Object = MibTableColumn
csqCosMutationToCos = _CsqCosMutationToCos_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 3, 3, 1, 2),
    _CsqCosMutationToCos_Type()
)
csqCosMutationToCos.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqCosMutationToCos.setStatus("current")
if mibBuilder.loadTexts:
    csqCosMutationToCos.setDescription("The output CoS value which the input CoS value maps to.")
_CsqMaxDscpMutationMap_Type = Unsigned32
_CsqMaxDscpMutationMap_Object = MibScalar
csqMaxDscpMutationMap = _CsqMaxDscpMutationMap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 3, 4),
    _CsqMaxDscpMutationMap_Type()
)
csqMaxDscpMutationMap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqMaxDscpMutationMap.setStatus("current")
if mibBuilder.loadTexts:
    csqMaxDscpMutationMap.setDescription("The maximum number of DSCP mutation map that can be supported in the device.")
_CsqDscpMutationTable_Object = MibTable
csqDscpMutationTable = _CsqDscpMutationTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 3, 5)
)
if mibBuilder.loadTexts:
    csqDscpMutationTable.setStatus("current")
if mibBuilder.loadTexts:
    csqDscpMutationTable.setDescription("This table indicates DSCP mutation maps in the device.")
_CsqDscpMutationEntry_Object = MibTableRow
csqDscpMutationEntry = _CsqDscpMutationEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 3, 5, 1)
)
csqDscpMutationEntry.setIndexNames(
    (1, "CISCO-SWITCH-QOS-MIB", "csqDscpMutationMapName"),
)
if mibBuilder.loadTexts:
    csqDscpMutationEntry.setStatus("current")
if mibBuilder.loadTexts:
    csqDscpMutationEntry.setDescription("Each row contains the status of this instance. A row instance can be created or removed by setting the appropriate value of its RowStatus object. Once the number of entries in this table reaches the maximum number of DSCP mutation map supported in the device denoted by csqMaxDscpMutationMap object, user must delete an existing entry in this table in order to create a new entry.")
_CsqDscpMutationMapName_Type = QosMutationMapName
_CsqDscpMutationMapName_Object = MibTableColumn
csqDscpMutationMapName = _CsqDscpMutationMapName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 3, 5, 1, 1),
    _CsqDscpMutationMapName_Type()
)
csqDscpMutationMapName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csqDscpMutationMapName.setStatus("current")
if mibBuilder.loadTexts:
    csqDscpMutationMapName.setDescription("The name of the DSCP mutation map.")
_CsqDscpMutationRowStatus_Type = RowStatus
_CsqDscpMutationRowStatus_Object = MibTableColumn
csqDscpMutationRowStatus = _CsqDscpMutationRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 3, 5, 1, 2),
    _CsqDscpMutationRowStatus_Type()
)
csqDscpMutationRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csqDscpMutationRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    csqDscpMutationRowStatus.setDescription("This object is used to manage the creation and deletion of rows in this table.")
_CsqDscpMutationMappingTable_Object = MibTable
csqDscpMutationMappingTable = _CsqDscpMutationMappingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 3, 6)
)
if mibBuilder.loadTexts:
    csqDscpMutationMappingTable.setStatus("current")
if mibBuilder.loadTexts:
    csqDscpMutationMappingTable.setDescription("This table provides management information for DSCP mutation mapping. DSCP mutation is applied to egress traffic. This mutation occurs after the mappings specified in csqDscpMappingTable.")
_CsqDscpMutationMappingEntry_Object = MibTableRow
csqDscpMutationMappingEntry = _CsqDscpMutationMappingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 3, 6, 1)
)
csqDscpMutationMappingEntry.setIndexNames(
    (0, "CISCO-SWITCH-QOS-MIB", "csqDscpMutationMapName"),
    (0, "CISCO-SWITCH-QOS-MIB", "csqDscpMutationFromDscp"),
)
if mibBuilder.loadTexts:
    csqDscpMutationMappingEntry.setStatus("current")
if mibBuilder.loadTexts:
    csqDscpMutationMappingEntry.setDescription("Each row contains the mapping from an input DSCP value to an output DSCP value. When the entry for csqDscpMutationMapName in the csqDscpMutationTable is created, corresponding entries in this table are initialized with a default mapping which is the identity function. When the entry for csqDscpMutationMapName in the csqDscpMutationTable is removed, corresponding entries in this table will also be deleted.")
_CsqDscpMutationFromDscp_Type = Dscp
_CsqDscpMutationFromDscp_Object = MibTableColumn
csqDscpMutationFromDscp = _CsqDscpMutationFromDscp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 3, 6, 1, 1),
    _CsqDscpMutationFromDscp_Type()
)
csqDscpMutationFromDscp.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csqDscpMutationFromDscp.setStatus("current")
if mibBuilder.loadTexts:
    csqDscpMutationFromDscp.setDescription("The input DSCP value being mapped to the output DSCP value in this mutation map.")
_CsqDscpMutationToDscp_Type = Dscp
_CsqDscpMutationToDscp_Object = MibTableColumn
csqDscpMutationToDscp = _CsqDscpMutationToDscp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 3, 6, 1, 2),
    _CsqDscpMutationToDscp_Type()
)
csqDscpMutationToDscp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqDscpMutationToDscp.setStatus("current")
if mibBuilder.loadTexts:
    csqDscpMutationToDscp.setDescription("The output DSCP value which the input DSCP value maps to.")
_CsqMaxExpMutationMap_Type = Unsigned32
_CsqMaxExpMutationMap_Object = MibScalar
csqMaxExpMutationMap = _CsqMaxExpMutationMap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 3, 7),
    _CsqMaxExpMutationMap_Type()
)
csqMaxExpMutationMap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqMaxExpMutationMap.setStatus("current")
if mibBuilder.loadTexts:
    csqMaxExpMutationMap.setDescription("The maximum number of EXP mutation can be supported in the device.")
_CsqExpMutationTable_Object = MibTable
csqExpMutationTable = _CsqExpMutationTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 3, 8)
)
if mibBuilder.loadTexts:
    csqExpMutationTable.setStatus("current")
if mibBuilder.loadTexts:
    csqExpMutationTable.setDescription("This table indicates EXP mutation maps in the device.")
_CsqExpMutationEntry_Object = MibTableRow
csqExpMutationEntry = _CsqExpMutationEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 3, 8, 1)
)
csqExpMutationEntry.setIndexNames(
    (1, "CISCO-SWITCH-QOS-MIB", "csqExpMutationMapName"),
)
if mibBuilder.loadTexts:
    csqExpMutationEntry.setStatus("current")
if mibBuilder.loadTexts:
    csqExpMutationEntry.setDescription("Each row contains the status of this instance. A row instance can be created or removed by setting the appropriate value of its RowStatus object. Once the number of entries in this table reaches the maximum number of EXP mutation map supported in the device denoted by csqMaxExpMutationMap object, user must delete an existing entry in this table in order to create a new entry.")
_CsqExpMutationMapName_Type = QosMutationMapName
_CsqExpMutationMapName_Object = MibTableColumn
csqExpMutationMapName = _CsqExpMutationMapName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 3, 8, 1, 1),
    _CsqExpMutationMapName_Type()
)
csqExpMutationMapName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csqExpMutationMapName.setStatus("current")
if mibBuilder.loadTexts:
    csqExpMutationMapName.setDescription("The name of the EXP mutation map.")
_CsqExpMutationRowStatus_Type = RowStatus
_CsqExpMutationRowStatus_Object = MibTableColumn
csqExpMutationRowStatus = _CsqExpMutationRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 3, 8, 1, 2),
    _CsqExpMutationRowStatus_Type()
)
csqExpMutationRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csqExpMutationRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    csqExpMutationRowStatus.setDescription("This object is used to manage the creation and deletion of rows in this table.")
_CsqExpMutationMappingTable_Object = MibTable
csqExpMutationMappingTable = _CsqExpMutationMappingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 3, 9)
)
if mibBuilder.loadTexts:
    csqExpMutationMappingTable.setStatus("current")
if mibBuilder.loadTexts:
    csqExpMutationMappingTable.setDescription("This table provides management information for EXP mutation mapping. EXP mutation is applied to egress traffic. This mutation occurs after the mapping specified in csqExpToDscpTable.")
_CsqExpMutationMappingEntry_Object = MibTableRow
csqExpMutationMappingEntry = _CsqExpMutationMappingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 3, 9, 1)
)
csqExpMutationMappingEntry.setIndexNames(
    (0, "CISCO-SWITCH-QOS-MIB", "csqExpMutationMapName"),
    (0, "CISCO-SWITCH-QOS-MIB", "csqExpMutationFromExp"),
)
if mibBuilder.loadTexts:
    csqExpMutationMappingEntry.setStatus("current")
if mibBuilder.loadTexts:
    csqExpMutationMappingEntry.setDescription("Each row contains the mapping from input EXP to output EXP value. When the entry for csqExpMutationMapName in the csqExpMutationTable is created, corresponding entries in this table are initialized with a default mapping which is the identity function. When the entry for csqExpMutationMapName in the csqExpMutationTable is removed, corresponding entries in this table will also be deleted.")
_CsqExpMutationFromExp_Type = QosMplsExpValue
_CsqExpMutationFromExp_Object = MibTableColumn
csqExpMutationFromExp = _CsqExpMutationFromExp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 3, 9, 1, 1),
    _CsqExpMutationFromExp_Type()
)
csqExpMutationFromExp.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csqExpMutationFromExp.setStatus("current")
if mibBuilder.loadTexts:
    csqExpMutationFromExp.setDescription("The input EXP value being mapped to the output EXP value in this mutation map.")
_CsqExpMutationToExp_Type = QosMplsExpValue
_CsqExpMutationToExp_Object = MibTableColumn
csqExpMutationToExp = _CsqExpMutationToExp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 3, 9, 1, 2),
    _CsqExpMutationToExp_Type()
)
csqExpMutationToExp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqExpMutationToExp.setStatus("current")
if mibBuilder.loadTexts:
    csqExpMutationToExp.setDescription("The output EXP value which the input EXP value maps to.")
_CsqIfMutationConfigTable_Object = MibTable
csqIfMutationConfigTable = _CsqIfMutationConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 3, 10)
)
if mibBuilder.loadTexts:
    csqIfMutationConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    csqIfMutationConfigTable.setDescription("A table containing the mutation configuration for mutation capable interface in the device. If a mutation capable interface does not have a row in this table, there is no mutation performed at such interface.")
_CsqIfMutationConfigEntry_Object = MibTableRow
csqIfMutationConfigEntry = _CsqIfMutationConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 3, 10, 1)
)
csqIfMutationConfigEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    csqIfMutationConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    csqIfMutationConfigEntry.setDescription("A row instance contains the name of CoS, DSCP and EXP mutation map and RowStatus object.")
_CsqIfCosMutationMap_Type = QosMutationMapNameOrEmpty
_CsqIfCosMutationMap_Object = MibTableColumn
csqIfCosMutationMap = _CsqIfCosMutationMap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 3, 10, 1, 1),
    _CsqIfCosMutationMap_Type()
)
csqIfCosMutationMap.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csqIfCosMutationMap.setStatus("current")
if mibBuilder.loadTexts:
    csqIfCosMutationMap.setDescription("This object specifies the name of CoS mutation map applied at this interface. If CoS mutation is not performed at the interface, then the value of this object is the zero-length string; otherwise, the value of this object must be the name of a row in the csqCosMutationTable. If a row in the csqCosMutationTable is deleted, all instances of this object which referenced the deleted row get changed to the zero-length string.")
_CsqIfDscpMutationMap_Type = QosMutationMapNameOrEmpty
_CsqIfDscpMutationMap_Object = MibTableColumn
csqIfDscpMutationMap = _CsqIfDscpMutationMap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 3, 10, 1, 2),
    _CsqIfDscpMutationMap_Type()
)
csqIfDscpMutationMap.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csqIfDscpMutationMap.setStatus("current")
if mibBuilder.loadTexts:
    csqIfDscpMutationMap.setDescription("This object specifies the name of DSCP mutation map applied at this interface. If DSCP mutation is not performed at the interface, then the value of this object is the zero-length string; otherwise, the value of this object must be the name of a row in the csqDscpMutationTable. If a row in the csqDscpMutationTable is deleted, all instances of this object which referenced the deleted row get changed to the zero-length string.")
_CsqIfExpMutationMap_Type = QosMutationMapNameOrEmpty
_CsqIfExpMutationMap_Object = MibTableColumn
csqIfExpMutationMap = _CsqIfExpMutationMap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 3, 10, 1, 3),
    _CsqIfExpMutationMap_Type()
)
csqIfExpMutationMap.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csqIfExpMutationMap.setStatus("current")
if mibBuilder.loadTexts:
    csqIfExpMutationMap.setDescription("This object specifies the name of EXP mutation map applied at this interface. If EXP mutation is not performed at the interface, then the value of this object is the zero-length string; otherwise, the value of this object must be the name of a row in the csqExpMutationTable. If a row in the csqExpMutationTable is deleted, all instances of this object which referenced the deleted row get changed to the zero-length string.")
_CsqIfMutationRowStatus_Type = RowStatus
_CsqIfMutationRowStatus_Object = MibTableColumn
csqIfMutationRowStatus = _CsqIfMutationRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 3, 10, 1, 4),
    _CsqIfMutationRowStatus_Type()
)
csqIfMutationRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csqIfMutationRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    csqIfMutationRowStatus.setDescription("This object is used to manage the creation, and deletion of rows in the table.")
_CsqInterface_ObjectIdentity = ObjectIdentity
csqInterface = _CsqInterface_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4)
)
_CsqIfConfigTable_Object = MibTable
csqIfConfigTable = _CsqIfConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 1)
)
if mibBuilder.loadTexts:
    csqIfConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    csqIfConfigTable.setDescription("This table provides QoS configuration for QoS manageable interface in the device.")
_CsqIfConfigEntry_Object = MibTableRow
csqIfConfigEntry = _CsqIfConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 1, 1)
)
csqIfConfigEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    csqIfConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    csqIfConfigEntry.setDescription("A row instance contains the default CoS value and trust state of a Qos manageable interface.")
_CsqIfDefaultCos_Type = QosLayer2Cos
_CsqIfDefaultCos_Object = MibTableColumn
csqIfDefaultCos = _CsqIfDefaultCos_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 1, 1, 1),
    _CsqIfDefaultCos_Type()
)
csqIfDefaultCos.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqIfDefaultCos.setStatus("current")
if mibBuilder.loadTexts:
    csqIfDefaultCos.setDescription("This object specifies the default CoS value configured at this physical interface. This default value will be assigned to packet which does not have a CoS value in its layer-2 header when the packet arrives at this interface or if the value of csqIfTrustState object for this physical interface is 'untrusted'.")


class _CsqIfTrustState_Type(Integer32):
    """Custom type csqIfTrustState based on Integer32"""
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
        *(("untrusted", 1),
          ("trustCoS", 2),
          ("trustIpPrec", 3),
          ("trustDscp", 4))
    )


_CsqIfTrustState_Type.__name__ = "Integer32"
_CsqIfTrustState_Object = MibTableColumn
csqIfTrustState = _CsqIfTrustState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 1, 1, 2),
    _CsqIfTrustState_Type()
)
csqIfTrustState.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqIfTrustState.setStatus("current")
if mibBuilder.loadTexts:
    csqIfTrustState.setDescription("This object is used to set the trust state of an interface. (whether the packets arriving at an interface are trusted to carry the correct data for classification.) If the object is untrusted(1), then the DSCP assigned to the packet is the layer2 CoS value denoted by csqIfDefaultCos object mapped to a DSCP by the CoS-to-DSCP mapping defined in object csqCosToDscpDscp. If this object is trustCoS(2), then the DSCP assigned to the packet is the layer2 CoS of the packet mapped to a DSCP by the CoS-to-DSCP mapping defined in object csqCosToDscpDscp. When this object is trustIpPrec(3), a DSCP is assigned to an IP packet according to the IP-Precedence-to-DSCP mapping defined by the values contained in csqIpPrecToDscpTable. For non-IP packets, trustIpPrec(3) has identical behavior as trustCoS(2). When this object is trustDscp(4), the DSCP contained in an IP packet is trusted as being the correct value to assign to it. For non-IP packets, trustDscp(4) has identical behavior as trustCoS(2).")


class _CsqIfQueueModeCpb_Type(Bits):
    """Custom type csqIfQueueModeCpb based on Bits"""
    namedValues = NamedValues(
        *(("cos", 0),
          ("dscp", 1))
    )

_CsqIfQueueModeCpb_Type.__name__ = "Bits"
_CsqIfQueueModeCpb_Object = MibTableColumn
csqIfQueueModeCpb = _CsqIfQueueModeCpb_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 1, 1, 3),
    _CsqIfQueueModeCpb_Type()
)
csqIfQueueModeCpb.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqIfQueueModeCpb.setStatus("current")
if mibBuilder.loadTexts:
    csqIfQueueModeCpb.setDescription("This object indicates the queue mode capability at this interface. 'cos' indicates that the interface is capable of queueing a packet based on the CoS value of the packet. 'dscp' indicates that the interface is capable of queueing a packet based on the DSCP value of the packet.")


class _CsqIfConfigQueueMode_Type(Integer32):
    """Custom type csqIfConfigQueueMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("cos", 1),
          ("dscp", 2))
    )


_CsqIfConfigQueueMode_Type.__name__ = "Integer32"
_CsqIfConfigQueueMode_Object = MibTableColumn
csqIfConfigQueueMode = _CsqIfConfigQueueMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 1, 1, 4),
    _CsqIfConfigQueueMode_Type()
)
csqIfConfigQueueMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqIfConfigQueueMode.setStatus("current")
if mibBuilder.loadTexts:
    csqIfConfigQueueMode.setDescription("Specifies the queueing mode at this interface. 'cos' indicates that the interface is queueing a packet based on the CoS value of the packet. This value can only be set if the 'cos' bit of csqIfQueueModeCpb is set. 'dscp' indicates that the interface is queueing a packet based on the DSCP value of the packet. This value can only be set if the 'dscp' bit of csqIfQueueModeCpb is set.")
_CsqIfIngressPolicyMap_Type = SnmpAdminString
_CsqIfIngressPolicyMap_Object = MibTableColumn
csqIfIngressPolicyMap = _CsqIfIngressPolicyMap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 1, 1, 5),
    _CsqIfIngressPolicyMap_Type()
)
csqIfIngressPolicyMap.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqIfIngressPolicyMap.setStatus("current")
if mibBuilder.loadTexts:
    csqIfIngressPolicyMap.setDescription("Specifies the name of an existing policy-map attached to this interface in ingress direction. If there is no such policy-map attached, the value of this object is zero-length string.")
_CsqIfEgressPolicyMap_Type = SnmpAdminString
_CsqIfEgressPolicyMap_Object = MibTableColumn
csqIfEgressPolicyMap = _CsqIfEgressPolicyMap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 1, 1, 6),
    _CsqIfEgressPolicyMap_Type()
)
csqIfEgressPolicyMap.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqIfEgressPolicyMap.setStatus("current")
if mibBuilder.loadTexts:
    csqIfEgressPolicyMap.setDescription("Specifies the name of an existing policy-map attached to this interface in egress direction. If there is no such policy-map attached, the value of this object is zero-length string.")
_CsqIfIngressQueueingEnable_Type = TruthValue
_CsqIfIngressQueueingEnable_Object = MibTableColumn
csqIfIngressQueueingEnable = _CsqIfIngressQueueingEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 1, 1, 7),
    _CsqIfIngressQueueingEnable_Type()
)
csqIfIngressQueueingEnable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqIfIngressQueueingEnable.setStatus("current")
if mibBuilder.loadTexts:
    csqIfIngressQueueingEnable.setDescription("This object indicates if ingress queueing is enabled at this interface. 'true' indicates ingress queueing is enabled. 'false' indicates ingress queueing is disabled.")
_CsqIfEgressQueueingEnable_Type = TruthValue
_CsqIfEgressQueueingEnable_Object = MibTableColumn
csqIfEgressQueueingEnable = _CsqIfEgressQueueingEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 1, 1, 8),
    _CsqIfEgressQueueingEnable_Type()
)
csqIfEgressQueueingEnable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqIfEgressQueueingEnable.setStatus("current")
if mibBuilder.loadTexts:
    csqIfEgressQueueingEnable.setDescription("This object indicates if egress queueing is enabled at this interface. 'true' indicates egress queueing is enabled. 'false' indicates egress queueing is disabled.")


class _CsqIfQueueingTrustState_Type(Integer32):
    """Custom type csqIfQueueingTrustState based on Integer32"""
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
        *(("untrusted", 1),
          ("trustCoS", 2),
          ("trustIpPrec", 3),
          ("trustDscp", 4))
    )


_CsqIfQueueingTrustState_Type.__name__ = "Integer32"
_CsqIfQueueingTrustState_Object = MibTableColumn
csqIfQueueingTrustState = _CsqIfQueueingTrustState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 1, 1, 9),
    _CsqIfQueueingTrustState_Type()
)
csqIfQueueingTrustState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqIfQueueingTrustState.setStatus("current")
if mibBuilder.loadTexts:
    csqIfQueueingTrustState.setDescription("This object indicates the queueing trust state of an interface. If the object is untrusted(1), then the DSCP assigned to the packet is the layer2 CoS value denoted by csqIfDefaultCos object mapped to a DSCP by the CoS-to-DSCP mapping defined in object csqCosToDscpDscp. If this object is trustCoS(2), then the DSCP assigned to the packet is the layer2 CoS of the packet mapped to a DSCP by the CoS-to-DSCP mapping defined in object csqCosToDscpDscp. When this object is trustIpPrec(3), a DSCP is assigned to an IP packet according to the IP-Precedence-to-DSCP mapping defined by the values contained in csqIpPrecToDscpTable. For non-IP packets, trustIpPrec(3) has identical behavior as trustCoS(2). When this object is trustDscp(4), the DSCP contained in an IP packet is trusted as being the correct value to assign to it. For non-IP packets, trustDscp(4) has identical behavior as trustCoS(2).")
_CsqIfCosToQueueTable_Object = MibTable
csqIfCosToQueueTable = _CsqIfCosToQueueTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 2)
)
if mibBuilder.loadTexts:
    csqIfCosToQueueTable.setStatus("current")
if mibBuilder.loadTexts:
    csqIfCosToQueueTable.setDescription("This table provides the information for and configuration of assigning packets to queues and thresholds based on their CoS value.")
_CsqIfCosToQueueEntry_Object = MibTableRow
csqIfCosToQueueEntry = _CsqIfCosToQueueEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 2, 1)
)
csqIfCosToQueueEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-SWITCH-QOS-MIB", "csqIfCosToQueueDirection"),
    (0, "CISCO-SWITCH-QOS-MIB", "csqIfCosToQueueCos"),
)
if mibBuilder.loadTexts:
    csqIfCosToQueueEntry.setStatus("current")
if mibBuilder.loadTexts:
    csqIfCosToQueueEntry.setDescription("The assignment of packets at an interface to a pair of queue and threshold based on their CoS value and traffic direction.")
_CsqIfCosToQueueDirection_Type = IfDirection
_CsqIfCosToQueueDirection_Object = MibTableColumn
csqIfCosToQueueDirection = _CsqIfCosToQueueDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 2, 1, 1),
    _CsqIfCosToQueueDirection_Type()
)
csqIfCosToQueueDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csqIfCosToQueueDirection.setStatus("current")
if mibBuilder.loadTexts:
    csqIfCosToQueueDirection.setDescription("The traffic direction of a packet.")
_CsqIfCosToQueueCos_Type = QosLayer2Cos
_CsqIfCosToQueueCos_Object = MibTableColumn
csqIfCosToQueueCos = _CsqIfCosToQueueCos_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 2, 1, 2),
    _CsqIfCosToQueueCos_Type()
)
csqIfCosToQueueCos.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csqIfCosToQueueCos.setStatus("current")
if mibBuilder.loadTexts:
    csqIfCosToQueueCos.setDescription("The CoS value of the packet which the queue and threshold assignment is based on.")
_CsqIfCosToQueueQueueNumber_Type = QosQueueNumber
_CsqIfCosToQueueQueueNumber_Object = MibTableColumn
csqIfCosToQueueQueueNumber = _CsqIfCosToQueueQueueNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 2, 1, 3),
    _CsqIfCosToQueueQueueNumber_Type()
)
csqIfCosToQueueQueueNumber.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqIfCosToQueueQueueNumber.setStatus("current")
if mibBuilder.loadTexts:
    csqIfCosToQueueQueueNumber.setDescription("The queue number where packet whose CoS value denoted by csqIfCosToQueueCos will be assigned to.")
_CsqIfCosToQueueThresholdNumber_Type = QosThresholdNumber
_CsqIfCosToQueueThresholdNumber_Object = MibTableColumn
csqIfCosToQueueThresholdNumber = _CsqIfCosToQueueThresholdNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 2, 1, 4),
    _CsqIfCosToQueueThresholdNumber_Type()
)
csqIfCosToQueueThresholdNumber.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqIfCosToQueueThresholdNumber.setStatus("current")
if mibBuilder.loadTexts:
    csqIfCosToQueueThresholdNumber.setDescription("The threshold number where packet whose CoS value denoted by csqIfCosToQueueCos will be assigned to.")
_CsqIfDscpToQueueTable_Object = MibTable
csqIfDscpToQueueTable = _CsqIfDscpToQueueTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 3)
)
if mibBuilder.loadTexts:
    csqIfDscpToQueueTable.setStatus("current")
if mibBuilder.loadTexts:
    csqIfDscpToQueueTable.setDescription("This table provides the information for and configuration of assigning packets to queues and thresholds based on their DSCP value and traffic direction.")
_CsqIfDscpToQueueEntry_Object = MibTableRow
csqIfDscpToQueueEntry = _CsqIfDscpToQueueEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 3, 1)
)
csqIfDscpToQueueEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-SWITCH-QOS-MIB", "csqIfDscpToQueueDirection"),
    (0, "CISCO-SWITCH-QOS-MIB", "csqIfDscpToQueueDscp"),
)
if mibBuilder.loadTexts:
    csqIfDscpToQueueEntry.setStatus("current")
if mibBuilder.loadTexts:
    csqIfDscpToQueueEntry.setDescription("The assignment of packets at an interface to a pair of queue and threshold based on their DSCP value and packets traffic direction.")
_CsqIfDscpToQueueDirection_Type = IfDirection
_CsqIfDscpToQueueDirection_Object = MibTableColumn
csqIfDscpToQueueDirection = _CsqIfDscpToQueueDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 3, 1, 1),
    _CsqIfDscpToQueueDirection_Type()
)
csqIfDscpToQueueDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csqIfDscpToQueueDirection.setStatus("current")
if mibBuilder.loadTexts:
    csqIfDscpToQueueDirection.setDescription("The traffic direction of a packet.")
_CsqIfDscpToQueueDscp_Type = Dscp
_CsqIfDscpToQueueDscp_Object = MibTableColumn
csqIfDscpToQueueDscp = _CsqIfDscpToQueueDscp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 3, 1, 2),
    _CsqIfDscpToQueueDscp_Type()
)
csqIfDscpToQueueDscp.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csqIfDscpToQueueDscp.setStatus("current")
if mibBuilder.loadTexts:
    csqIfDscpToQueueDscp.setDescription("The DSCP value of the packet which the queue and threshold assignment is based on.")
_CsqIfDscpToQueueQueueNumber_Type = QosQueueNumber
_CsqIfDscpToQueueQueueNumber_Object = MibTableColumn
csqIfDscpToQueueQueueNumber = _CsqIfDscpToQueueQueueNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 3, 1, 3),
    _CsqIfDscpToQueueQueueNumber_Type()
)
csqIfDscpToQueueQueueNumber.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqIfDscpToQueueQueueNumber.setStatus("current")
if mibBuilder.loadTexts:
    csqIfDscpToQueueQueueNumber.setDescription("The queue number where packet whose DSCP value denoted by csqIfDscpToQueueDscp will be assigned to.")
_CsqIfDscpToQueueThresholdNumber_Type = QosThresholdNumber
_CsqIfDscpToQueueThresholdNumber_Object = MibTableColumn
csqIfDscpToQueueThresholdNumber = _CsqIfDscpToQueueThresholdNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 3, 1, 4),
    _CsqIfDscpToQueueThresholdNumber_Type()
)
csqIfDscpToQueueThresholdNumber.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqIfDscpToQueueThresholdNumber.setStatus("current")
if mibBuilder.loadTexts:
    csqIfDscpToQueueThresholdNumber.setDescription("The threshold number where packet whose DSCP value denoted by csqIfDscpToQueueDscp will be assigned to.")
_CsqIfDropConfigTable_Object = MibTable
csqIfDropConfigTable = _CsqIfDropConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 4)
)
if mibBuilder.loadTexts:
    csqIfDropConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    csqIfDropConfigTable.setDescription("This table maintains threshold parameters for the specified queue number and threshold number of an interface.")
_CsqIfDropConfigEntry_Object = MibTableRow
csqIfDropConfigEntry = _CsqIfDropConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 4, 1)
)
csqIfDropConfigEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-SWITCH-QOS-MIB", "csqIfDropConfigDirection"),
    (0, "CISCO-SWITCH-QOS-MIB", "csqIfDropConfigQueueIndex"),
    (0, "CISCO-SWITCH-QOS-MIB", "csqIfDropConfigThresholdIndex"),
)
if mibBuilder.loadTexts:
    csqIfDropConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    csqIfDropConfigEntry.setDescription("For each threshold of a queue, there are parameters to set on the threshold. This entry contains the parameters.")
_CsqIfDropConfigDirection_Type = IfDirection
_CsqIfDropConfigDirection_Object = MibTableColumn
csqIfDropConfigDirection = _CsqIfDropConfigDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 4, 1, 1),
    _CsqIfDropConfigDirection_Type()
)
csqIfDropConfigDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csqIfDropConfigDirection.setStatus("current")
if mibBuilder.loadTexts:
    csqIfDropConfigDirection.setDescription("Indicates the queue direction.")
_CsqIfDropConfigQueueIndex_Type = QosQueueNumber
_CsqIfDropConfigQueueIndex_Object = MibTableColumn
csqIfDropConfigQueueIndex = _CsqIfDropConfigQueueIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 4, 1, 2),
    _CsqIfDropConfigQueueIndex_Type()
)
csqIfDropConfigQueueIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csqIfDropConfigQueueIndex.setStatus("current")
if mibBuilder.loadTexts:
    csqIfDropConfigQueueIndex.setDescription("Indicates queue number.")
_CsqIfDropConfigThresholdIndex_Type = QosThresholdNumber
_CsqIfDropConfigThresholdIndex_Object = MibTableColumn
csqIfDropConfigThresholdIndex = _CsqIfDropConfigThresholdIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 4, 1, 3),
    _CsqIfDropConfigThresholdIndex_Type()
)
csqIfDropConfigThresholdIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csqIfDropConfigThresholdIndex.setStatus("current")
if mibBuilder.loadTexts:
    csqIfDropConfigThresholdIndex.setDescription("Indicates threshold number.")


class _CsqIfDropConfigDropAlgorithm_Type(Integer32):
    """Custom type csqIfDropConfigDropAlgorithm based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("tailDrop", 1),
          ("wred", 2))
    )


_CsqIfDropConfigDropAlgorithm_Type.__name__ = "Integer32"
_CsqIfDropConfigDropAlgorithm_Object = MibTableColumn
csqIfDropConfigDropAlgorithm = _CsqIfDropConfigDropAlgorithm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 4, 1, 4),
    _CsqIfDropConfigDropAlgorithm_Type()
)
csqIfDropConfigDropAlgorithm.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqIfDropConfigDropAlgorithm.setStatus("current")
if mibBuilder.loadTexts:
    csqIfDropConfigDropAlgorithm.setDescription("Specifies the drop algorithm running at this queue and threshold. 'tailDrop' indicates that this queue and threshold drops packet using tail-drop algorithm. This value is configurable only if 'tailDrop' bit in the value of qosIfCapabilities object for the same ifIndex and traffic direction is set. 'wred' indicates that WRED algorithm is used. This value is configurable only if 'wred' bit in the value of qosIfCapabilities object for the same ifIndex and traffic direction is set.")


class _CsqIfDropConfigDropThreshold_Type(Percent):
    """Custom type csqIfDropConfigDropThreshold based on Percent"""
    subtypeSpec = Percent.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CsqIfDropConfigDropThreshold_Type.__name__ = "Percent"
_CsqIfDropConfigDropThreshold_Object = MibTableColumn
csqIfDropConfigDropThreshold = _CsqIfDropConfigDropThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 4, 1, 5),
    _CsqIfDropConfigDropThreshold_Type()
)
csqIfDropConfigDropThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqIfDropConfigDropThreshold.setStatus("current")
if mibBuilder.loadTexts:
    csqIfDropConfigDropThreshold.setDescription("This object specifies the drop threshold parameter for a pair of queue and threshold of an interface when the drop algorithm is tail drop. Once the packets in the buffer is more than the value of this object, the incoming packets of the buffer are dropped. The value is a percentage of the full buffer. This object is configurable only if 'tailDrop' bit in the value of qosIfCapabilities for the same ifIndex and traffic direction is set. If value of csqIfDropConfigAlgorithm is not 'tailDrop', this object value has no effect. If value of csqIfDropConfigQueueBuffer is not 'percent', this object value has no effect.")
_CsqIfDropConfigMinWredThreshold_Type = Percent
_CsqIfDropConfigMinWredThreshold_Object = MibTableColumn
csqIfDropConfigMinWredThreshold = _CsqIfDropConfigMinWredThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 4, 1, 6),
    _CsqIfDropConfigMinWredThreshold_Type()
)
csqIfDropConfigMinWredThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqIfDropConfigMinWredThreshold.setStatus("current")
if mibBuilder.loadTexts:
    csqIfDropConfigMinWredThreshold.setDescription("This object specifies the min WRED threshold parameter of a threshold number for the specific interface when WRED drop algorithm is used. WRED (Weighted Random Early Detect) is a mechanism which drops packets fairly during congestion so that adaptive applications can react to congestion. This object specifies a percentage of the buffer size. This object is configurable only if 'wred' bit in the value of qosIfCapabilities object for the same ifIndex and traffic direction is set. If value of csqIfDropConfigAlgorithm is not 'wred', this object value has no effect.")


class _CsqIfDropConfigMaxWredThreshold_Type(Percent):
    """Custom type csqIfDropConfigMaxWredThreshold based on Percent"""
    subtypeSpec = Percent.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CsqIfDropConfigMaxWredThreshold_Type.__name__ = "Percent"
_CsqIfDropConfigMaxWredThreshold_Object = MibTableColumn
csqIfDropConfigMaxWredThreshold = _CsqIfDropConfigMaxWredThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 4, 1, 7),
    _CsqIfDropConfigMaxWredThreshold_Type()
)
csqIfDropConfigMaxWredThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqIfDropConfigMaxWredThreshold.setStatus("current")
if mibBuilder.loadTexts:
    csqIfDropConfigMaxWredThreshold.setDescription("This object specifies the max WRED threshold parameter of a threshold number for the specific interface when WRED drop algorithm is used. This object is configurable only if 'wred' bit in the value of qosIfCapabilities object for the same ifIndex and traffic direction is set. If value of csqIfDropConfigAlgorithm is not 'wred', this object value has no effect.")


class _CsqIfDropConfigQueueBuffer_Type(Integer32):
    """Custom type csqIfDropConfigQueueBuffer based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("shared", 1),
          ("dedicated", 2),
          ("percent", 3))
    )


_CsqIfDropConfigQueueBuffer_Type.__name__ = "Integer32"
_CsqIfDropConfigQueueBuffer_Object = MibTableColumn
csqIfDropConfigQueueBuffer = _CsqIfDropConfigQueueBuffer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 4, 1, 8),
    _CsqIfDropConfigQueueBuffer_Type()
)
csqIfDropConfigQueueBuffer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqIfDropConfigQueueBuffer.setStatus("current")
if mibBuilder.loadTexts:
    csqIfDropConfigQueueBuffer.setDescription("This object specifies how the queue buffer behaves when the drop algorithm is tail drop. 'shared' indicates that the queue buffer is shared among all queues at the interface. 'dedicated' indicates that each queue will be assigned a dedicated portion of the queue buffer. 'percent' indicates that a percentage of the queue buffer can be configured for each queue. The percentage value can be configured via csqIfDropConfigDropThreshold object. This object is configurable only if 'tailDrop' bit in the value of qosIfCapabilities for the same ifIndex and traffic direction is set. If value of csqIfDropConfigAlgorithm is not 'tailDrop', this object value has no effect.")
_CsqIfQueueTable_Object = MibTable
csqIfQueueTable = _CsqIfQueueTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 5)
)
if mibBuilder.loadTexts:
    csqIfQueueTable.setStatus("current")
if mibBuilder.loadTexts:
    csqIfQueueTable.setDescription("A table containing configuration parameter for each queue on a QOS managable interface.")
_CsqIfQueueEntry_Object = MibTableRow
csqIfQueueEntry = _CsqIfQueueEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 5, 1)
)
csqIfQueueEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-SWITCH-QOS-MIB", "csqIfQueueDirection"),
    (0, "CISCO-SWITCH-QOS-MIB", "csqIfQueueNumber"),
)
if mibBuilder.loadTexts:
    csqIfQueueEntry.setStatus("current")
if mibBuilder.loadTexts:
    csqIfQueueEntry.setDescription("A set of WRR weight and queue size allocation weight for ingress or egress of a specific queue.")
_CsqIfQueueDirection_Type = IfDirection
_CsqIfQueueDirection_Object = MibTableColumn
csqIfQueueDirection = _CsqIfQueueDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 5, 1, 1),
    _CsqIfQueueDirection_Type()
)
csqIfQueueDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csqIfQueueDirection.setStatus("current")
if mibBuilder.loadTexts:
    csqIfQueueDirection.setDescription("Indicates the queue direction.")
_CsqIfQueueNumber_Type = QosQueueNumber
_CsqIfQueueNumber_Object = MibTableColumn
csqIfQueueNumber = _CsqIfQueueNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 5, 1, 2),
    _CsqIfQueueNumber_Type()
)
csqIfQueueNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csqIfQueueNumber.setStatus("current")
if mibBuilder.loadTexts:
    csqIfQueueNumber.setDescription("Indicates queue number.")


class _CsqIfQueueWrrWeight_Type(Unsigned32):
    """Custom type csqIfQueueWrrWeight based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CsqIfQueueWrrWeight_Type.__name__ = "Unsigned32"
_CsqIfQueueWrrWeight_Object = MibTableColumn
csqIfQueueWrrWeight = _CsqIfQueueWrrWeight_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 5, 1, 3),
    _CsqIfQueueWrrWeight_Type()
)
csqIfQueueWrrWeight.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqIfQueueWrrWeight.setStatus("current")
if mibBuilder.loadTexts:
    csqIfQueueWrrWeight.setDescription("Specifies the WRR weight. This object is configurable only if the value of csqIfQueueScheduling is 'wrr'. When the value of csqIfQueueScheduling is not 'wrr', the value of this object has no effect.")
_CsqIfQueueSizeWeight_Type = Unsigned32
_CsqIfQueueSizeWeight_Object = MibTableColumn
csqIfQueueSizeWeight = _CsqIfQueueSizeWeight_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 5, 1, 4),
    _CsqIfQueueSizeWeight_Type()
)
csqIfQueueSizeWeight.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqIfQueueSizeWeight.setStatus("current")
if mibBuilder.loadTexts:
    csqIfQueueSizeWeight.setDescription("Specifies the queue size weight.")


class _CsqIfQueueStatsGranularity_Type(Integer32):
    """Custom type csqIfQueueStatsGranularity based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("perQueue", 1),
          ("perQueueThresh", 2))
    )


_CsqIfQueueStatsGranularity_Type.__name__ = "Integer32"
_CsqIfQueueStatsGranularity_Object = MibTableColumn
csqIfQueueStatsGranularity = _CsqIfQueueStatsGranularity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 5, 1, 5),
    _CsqIfQueueStatsGranularity_Type()
)
csqIfQueueStatsGranularity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqIfQueueStatsGranularity.setStatus("current")
if mibBuilder.loadTexts:
    csqIfQueueStatsGranularity.setDescription("Indicates whether QoS statistics is maintained per queue or per queue per threshold. 'perQueue' indicates that QoS statistics is maintained per queue. 'perQueueThresh' indicates that QoS statistics is maintained per queue per threshold.")
_CsqIfQueueClassMapName_Type = SnmpAdminString
_CsqIfQueueClassMapName_Object = MibTableColumn
csqIfQueueClassMapName = _CsqIfQueueClassMapName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 5, 1, 6),
    _CsqIfQueueClassMapName_Type()
)
csqIfQueueClassMapName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqIfQueueClassMapName.setStatus("current")
if mibBuilder.loadTexts:
    csqIfQueueClassMapName.setDescription("Specifies the name of an existing class-map attached at this interface for a queue in the specified direction. If there is no such class-map attached, the value of this object is zero-length string.")


class _CsqIfQueueScheduling_Type(Integer32):
    """Custom type csqIfQueueScheduling based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("wrr", 1),
          ("srr", 2))
    )


_CsqIfQueueScheduling_Type.__name__ = "Integer32"
_CsqIfQueueScheduling_Object = MibTableColumn
csqIfQueueScheduling = _CsqIfQueueScheduling_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 5, 1, 7),
    _CsqIfQueueScheduling_Type()
)
csqIfQueueScheduling.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqIfQueueScheduling.setStatus("current")
if mibBuilder.loadTexts:
    csqIfQueueScheduling.setDescription("Specifies the queue scheduling method. 'wrr' indicates that the queue scheduling method is Weight Round Robin. 'srr' indicates that the queue scheduling method is Shaped Round Robin.")


class _CsqIfQueueSrrWeight_Type(Unsigned32):
    """Custom type csqIfQueueSrrWeight based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CsqIfQueueSrrWeight_Type.__name__ = "Unsigned32"
_CsqIfQueueSrrWeight_Object = MibTableColumn
csqIfQueueSrrWeight = _CsqIfQueueSrrWeight_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 5, 1, 8),
    _CsqIfQueueSrrWeight_Type()
)
csqIfQueueSrrWeight.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqIfQueueSrrWeight.setStatus("current")
if mibBuilder.loadTexts:
    csqIfQueueSrrWeight.setDescription("Specifies the SRR weight. This object is configurable only if the value of csqIfQueueScheduling is 'srr'. When the value of csqIfQueueScheduling is not 'srr', the value of this object has no effect.")
_CsqIfModeConfigTable_Object = MibTable
csqIfModeConfigTable = _CsqIfModeConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 6)
)
if mibBuilder.loadTexts:
    csqIfModeConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    csqIfModeConfigTable.setDescription("A table used to configure the QoS mode for layer-2 interface.")
_CsqIfModeConfigEntry_Object = MibTableRow
csqIfModeConfigEntry = _CsqIfModeConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 6, 1)
)
csqIfModeConfigEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    csqIfModeConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    csqIfModeConfigEntry.setDescription("An entry containing QoS mode information of layer-2 interface.")
_CsqIfVlanBasedQosModeEnable_Type = TruthValue
_CsqIfVlanBasedQosModeEnable_Object = MibTableColumn
csqIfVlanBasedQosModeEnable = _CsqIfVlanBasedQosModeEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 6, 1, 1),
    _CsqIfVlanBasedQosModeEnable_Type()
)
csqIfVlanBasedQosModeEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqIfVlanBasedQosModeEnable.setStatus("current")
if mibBuilder.loadTexts:
    csqIfVlanBasedQosModeEnable.setDescription("Specifies if VLAN-based mode is enabled or disabled at the specified interface. If 'true', policy map that is attached to this interface has no effect, and QoS is driven by the policy map that is attached to the corresponding VLAN interface that this interface belongs to. Otherwise, the value of this object is 'false'.")
_CsqIfConsistencyCheckTable_Object = MibTable
csqIfConsistencyCheckTable = _CsqIfConsistencyCheckTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 7)
)
if mibBuilder.loadTexts:
    csqIfConsistencyCheckTable.setStatus("current")
if mibBuilder.loadTexts:
    csqIfConsistencyCheckTable.setDescription("A table used to configure the QoS-port attribute consistency check for Port Channel interface identified by ifIndex. QoS-port attribute consistency check consists of but not limited to checking for members of a Port Channel interface having the same queue type.")
_CsqIfConsistencyCheckEntry_Object = MibTableRow
csqIfConsistencyCheckEntry = _CsqIfConsistencyCheckEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 7, 1)
)
csqIfConsistencyCheckEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    csqIfConsistencyCheckEntry.setStatus("current")
if mibBuilder.loadTexts:
    csqIfConsistencyCheckEntry.setDescription("An entry containing QoS-port attribute consistency check information of Port Channel interface.")
_CsqIfConsistencyCheckEnable_Type = TruthValue
_CsqIfConsistencyCheckEnable_Object = MibTableColumn
csqIfConsistencyCheckEnable = _CsqIfConsistencyCheckEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 7, 1, 1),
    _CsqIfConsistencyCheckEnable_Type()
)
csqIfConsistencyCheckEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqIfConsistencyCheckEnable.setStatus("current")
if mibBuilder.loadTexts:
    csqIfConsistencyCheckEnable.setDescription("Specifies if QoS-port attribute consitency check is enabled or disabled at the specified channel interface. If 'true', QoS-port attribute consistency check is enabled. If 'false', QoS-port attribute consistency check is disabled.")
_CsqIfQosGroupInfoTable_Object = MibTable
csqIfQosGroupInfoTable = _CsqIfQosGroupInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 8)
)
if mibBuilder.loadTexts:
    csqIfQosGroupInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    csqIfQosGroupInfoTable.setDescription("This table provides QoS group information for QoS manageable interfaces in the device.")
_CsqIfQosGroupInfoEntry_Object = MibTableRow
csqIfQosGroupInfoEntry = _CsqIfQosGroupInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 8, 1)
)
csqIfQosGroupInfoEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-SWITCH-QOS-MIB", "csqIfQosGroupInfoDirection"),
    (0, "CISCO-SWITCH-QOS-MIB", "csqIfQosGroupInfoGroupNumber"),
)
if mibBuilder.loadTexts:
    csqIfQosGroupInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    csqIfQosGroupInfoEntry.setDescription("A row instance contains Qos group information, which are per interface (ifIndex), per traffic direction, per QoS group.")
_CsqIfQosGroupInfoDirection_Type = IfDirection
_CsqIfQosGroupInfoDirection_Object = MibTableColumn
csqIfQosGroupInfoDirection = _CsqIfQosGroupInfoDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 8, 1, 1),
    _CsqIfQosGroupInfoDirection_Type()
)
csqIfQosGroupInfoDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csqIfQosGroupInfoDirection.setStatus("current")
if mibBuilder.loadTexts:
    csqIfQosGroupInfoDirection.setDescription("This object indicates traffic direction.")
_CsqIfQosGroupInfoGroupNumber_Type = Unsigned32
_CsqIfQosGroupInfoGroupNumber_Object = MibTableColumn
csqIfQosGroupInfoGroupNumber = _CsqIfQosGroupInfoGroupNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 8, 1, 2),
    _CsqIfQosGroupInfoGroupNumber_Type()
)
csqIfQosGroupInfoGroupNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csqIfQosGroupInfoGroupNumber.setStatus("current")
if mibBuilder.loadTexts:
    csqIfQosGroupInfoGroupNumber.setDescription("This object indicates a specific QoS group.")
_CsqIfQosGroupInfoQueueSize_Type = Unsigned32
_CsqIfQosGroupInfoQueueSize_Object = MibTableColumn
csqIfQosGroupInfoQueueSize = _CsqIfQosGroupInfoQueueSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 8, 1, 3),
    _CsqIfQosGroupInfoQueueSize_Type()
)
csqIfQosGroupInfoQueueSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqIfQosGroupInfoQueueSize.setStatus("current")
if mibBuilder.loadTexts:
    csqIfQosGroupInfoQueueSize.setDescription("This object indicates the ingress queue size. Value 0 indicates it's not applicable for this direction.")
_CsqIfQosGroupInfoHwMTU_Type = Unsigned32
_CsqIfQosGroupInfoHwMTU_Object = MibTableColumn
csqIfQosGroupInfoHwMTU = _CsqIfQosGroupInfoHwMTU_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 8, 1, 4),
    _CsqIfQosGroupInfoHwMTU_Type()
)
csqIfQosGroupInfoHwMTU.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqIfQosGroupInfoHwMTU.setStatus("current")
if mibBuilder.loadTexts:
    csqIfQosGroupInfoHwMTU.setDescription("This object indicates the hardware MTU. Value 0 indicates it's not applicable for this direction.")
_CsqIfQosGroupInfoMTU_Type = Unsigned32
_CsqIfQosGroupInfoMTU_Object = MibTableColumn
csqIfQosGroupInfoMTU = _CsqIfQosGroupInfoMTU_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 8, 1, 5),
    _CsqIfQosGroupInfoMTU_Type()
)
csqIfQosGroupInfoMTU.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqIfQosGroupInfoMTU.setStatus("current")
if mibBuilder.loadTexts:
    csqIfQosGroupInfoMTU.setDescription("This object indicates the MTU applied via QoS policy. Value 0 indicates it's not applicable for this direction.")


class _CsqIfQosGroupInfoDropType_Type(Integer32):
    """Custom type csqIfQosGroupInfoDropType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("drop", 1),
          ("noDrop", 2),
          ("notApplicable", 3))
    )


_CsqIfQosGroupInfoDropType_Type.__name__ = "Integer32"
_CsqIfQosGroupInfoDropType_Object = MibTableColumn
csqIfQosGroupInfoDropType = _CsqIfQosGroupInfoDropType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 8, 1, 6),
    _CsqIfQosGroupInfoDropType_Type()
)
csqIfQosGroupInfoDropType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqIfQosGroupInfoDropType.setStatus("current")
if mibBuilder.loadTexts:
    csqIfQosGroupInfoDropType.setDescription("This object indicates the drop type.")
_CsqIfQosGroupInfoResumeThresh_Type = Unsigned32
_CsqIfQosGroupInfoResumeThresh_Object = MibTableColumn
csqIfQosGroupInfoResumeThresh = _CsqIfQosGroupInfoResumeThresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 8, 1, 7),
    _CsqIfQosGroupInfoResumeThresh_Type()
)
csqIfQosGroupInfoResumeThresh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqIfQosGroupInfoResumeThresh.setStatus("current")
if mibBuilder.loadTexts:
    csqIfQosGroupInfoResumeThresh.setDescription("This object indicates the buffer limit (In Bytes) at which the port resumes the peer. Value 0 indicates it's not applicable for this direction.")
_CsqIfQosGroupInfoPauseThresh_Type = Unsigned32
_CsqIfQosGroupInfoPauseThresh_Object = MibTableColumn
csqIfQosGroupInfoPauseThresh = _CsqIfQosGroupInfoPauseThresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 8, 1, 8),
    _CsqIfQosGroupInfoPauseThresh_Type()
)
csqIfQosGroupInfoPauseThresh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqIfQosGroupInfoPauseThresh.setStatus("current")
if mibBuilder.loadTexts:
    csqIfQosGroupInfoPauseThresh.setDescription("This object indicates the buffer limit (In Bytes) at which the port pauses the peer. Value 0 indicates it's not applicable for this direction.")


class _CsqIfQosGroupInfoScheduling_Type(Integer32):
    """Custom type csqIfQosGroupInfoScheduling based on Integer32"""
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
        *(("wrr", 1),
          ("priority", 2),
          ("dwrr", 3),
          ("notApplicable", 4))
    )


_CsqIfQosGroupInfoScheduling_Type.__name__ = "Integer32"
_CsqIfQosGroupInfoScheduling_Object = MibTableColumn
csqIfQosGroupInfoScheduling = _CsqIfQosGroupInfoScheduling_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 8, 1, 9),
    _CsqIfQosGroupInfoScheduling_Type()
)
csqIfQosGroupInfoScheduling.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqIfQosGroupInfoScheduling.setStatus("current")
if mibBuilder.loadTexts:
    csqIfQosGroupInfoScheduling.setDescription("This object indicates the scheduling type applied via QoS policy.")
_CsqIfQosGroupInfoBandwidth_Type = Unsigned32
_CsqIfQosGroupInfoBandwidth_Object = MibTableColumn
csqIfQosGroupInfoBandwidth = _CsqIfQosGroupInfoBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 8, 1, 10),
    _CsqIfQosGroupInfoBandwidth_Type()
)
csqIfQosGroupInfoBandwidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqIfQosGroupInfoBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    csqIfQosGroupInfoBandwidth.setDescription("This object indicates the bandwidth. Value 0 indicates it's not applicable for this direction.")


class _CsqIfQosGroupInfoBandwidthUnits_Type(Integer32):
    """Custom type csqIfQosGroupInfoBandwidthUnits based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("kbps", 1),
          ("percentage", 2),
          ("notApplicable", 3))
    )


_CsqIfQosGroupInfoBandwidthUnits_Type.__name__ = "Integer32"
_CsqIfQosGroupInfoBandwidthUnits_Object = MibTableColumn
csqIfQosGroupInfoBandwidthUnits = _CsqIfQosGroupInfoBandwidthUnits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 8, 1, 11),
    _CsqIfQosGroupInfoBandwidthUnits_Type()
)
csqIfQosGroupInfoBandwidthUnits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqIfQosGroupInfoBandwidthUnits.setStatus("current")
if mibBuilder.loadTexts:
    csqIfQosGroupInfoBandwidthUnits.setDescription("This object indicates the unit of csqIfQosGroupInfoBandwidth.")
_CsqIfQosGroupInfoShapeMinThresh_Type = Unsigned32
_CsqIfQosGroupInfoShapeMinThresh_Object = MibTableColumn
csqIfQosGroupInfoShapeMinThresh = _CsqIfQosGroupInfoShapeMinThresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 8, 1, 12),
    _CsqIfQosGroupInfoShapeMinThresh_Type()
)
csqIfQosGroupInfoShapeMinThresh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqIfQosGroupInfoShapeMinThresh.setStatus("current")
if mibBuilder.loadTexts:
    csqIfQosGroupInfoShapeMinThresh.setDescription("This object indicates the shape minimum threshold. Value 0 indicates it's not applicable for this direction.")
_CsqIfQosGroupInfoShapeMaxThresh_Type = Unsigned32
_CsqIfQosGroupInfoShapeMaxThresh_Object = MibTableColumn
csqIfQosGroupInfoShapeMaxThresh = _CsqIfQosGroupInfoShapeMaxThresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 8, 1, 13),
    _CsqIfQosGroupInfoShapeMaxThresh_Type()
)
csqIfQosGroupInfoShapeMaxThresh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqIfQosGroupInfoShapeMaxThresh.setStatus("current")
if mibBuilder.loadTexts:
    csqIfQosGroupInfoShapeMaxThresh.setDescription("This object indicates the shape maximum threshold. Value 0 indicates it's not applicable for this direction.")


class _CsqIfQosGroupInfoShapeUnits_Type(Integer32):
    """Custom type csqIfQosGroupInfoShapeUnits based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("kbps", 1),
          ("percentage", 2),
          ("notApplicable", 3))
    )


_CsqIfQosGroupInfoShapeUnits_Type.__name__ = "Integer32"
_CsqIfQosGroupInfoShapeUnits_Object = MibTableColumn
csqIfQosGroupInfoShapeUnits = _CsqIfQosGroupInfoShapeUnits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 4, 8, 1, 14),
    _CsqIfQosGroupInfoShapeUnits_Type()
)
csqIfQosGroupInfoShapeUnits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqIfQosGroupInfoShapeUnits.setStatus("current")
if mibBuilder.loadTexts:
    csqIfQosGroupInfoShapeUnits.setDescription("This object indicates the unit of csqIfQosGroupInfoShapeMinThresh and csqIfQosGroupInfoShapeMaxThresh.")
_CsqStatistics_ObjectIdentity = ObjectIdentity
csqStatistics = _CsqStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5)
)
_CsqIfStatsTable_Object = MibTable
csqIfStatsTable = _CsqIfStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 1)
)
if mibBuilder.loadTexts:
    csqIfStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    csqIfStatsTable.setDescription("A table containing QoS statistics counters per QoS manageable interface.")
_CsqIfStatsEntry_Object = MibTableRow
csqIfStatsEntry = _CsqIfStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 1, 1)
)
csqIfStatsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-SWITCH-QOS-MIB", "csqIfStatsDirection"),
    (0, "CISCO-SWITCH-QOS-MIB", "csqIfStatsQueueNumber"),
    (0, "CISCO-SWITCH-QOS-MIB", "csqIfStatsThresholdNumber"),
)
if mibBuilder.loadTexts:
    csqIfStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    csqIfStatsEntry.setDescription("An entry contains statistics, such as a drop packet counter, which are per interface (ifIndex), per direction, per queue and per threshold.")
_CsqIfStatsDirection_Type = IfDirection
_CsqIfStatsDirection_Object = MibTableColumn
csqIfStatsDirection = _CsqIfStatsDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 1, 1, 1),
    _CsqIfStatsDirection_Type()
)
csqIfStatsDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csqIfStatsDirection.setStatus("current")
if mibBuilder.loadTexts:
    csqIfStatsDirection.setDescription("Indicates traffic direction of an interface.")
_CsqIfStatsQueueNumber_Type = QosQueueNumber
_CsqIfStatsQueueNumber_Object = MibTableColumn
csqIfStatsQueueNumber = _CsqIfStatsQueueNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 1, 1, 2),
    _CsqIfStatsQueueNumber_Type()
)
csqIfStatsQueueNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csqIfStatsQueueNumber.setStatus("current")
if mibBuilder.loadTexts:
    csqIfStatsQueueNumber.setDescription("Indicates the queue number of the interface for which statistics are collected. For example : if the interface has a queue type of oneP2Q2t, this index value can be 1, 2, 3.")
_CsqIfStatsThresholdNumber_Type = QosThresholdNumber
_CsqIfStatsThresholdNumber_Object = MibTableColumn
csqIfStatsThresholdNumber = _CsqIfStatsThresholdNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 1, 1, 3),
    _CsqIfStatsThresholdNumber_Type()
)
csqIfStatsThresholdNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csqIfStatsThresholdNumber.setStatus("current")
if mibBuilder.loadTexts:
    csqIfStatsThresholdNumber.setDescription("Indicates the threshold number of a queue on the interface for which statistics are collected. For example : if the interface has a queue type of oneP2Q2t, this index value can be 1, 2. If the value of the corresponding csqIfQueueStatsGranularity for the queue that this csqIfStatsThresholdNumber belongs to is 'perQueue', this csqIfStatsThresholdNumber index value is always 1.")
_CsqIfStatsDropPkts_Type = Counter64
_CsqIfStatsDropPkts_Object = MibTableColumn
csqIfStatsDropPkts = _CsqIfStatsDropPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 1, 1, 4),
    _CsqIfStatsDropPkts_Type()
)
csqIfStatsDropPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqIfStatsDropPkts.setStatus("current")
if mibBuilder.loadTexts:
    csqIfStatsDropPkts.setDescription("The number of packets that have been received then dropped from the interface because they exceeded the threshold value configured at this queue and threshold of this interface.")
_CsqModuleStatsTable_Object = MibTable
csqModuleStatsTable = _CsqModuleStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 2)
)
if mibBuilder.loadTexts:
    csqModuleStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleStatsTable.setDescription("A table decribes QoS statistics counters per module that is capable of providing this information. Such module is identified by the entPhysicalIndex in ENTITY-MIB.")
_CsqModuleStatsEntry_Object = MibTableRow
csqModuleStatsEntry = _CsqModuleStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 2, 1)
)
csqModuleStatsEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    csqModuleStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleStatsEntry.setDescription("An entry contains per-module (entPhysicalIndex) statistics such as the number of dropped packets due to policing, number of IP packets with their ToS and CoS value changed, number of non IP packets with their CoS value changed, and number of MPLS packets with their EXP value changed.")
_CsqModuleDropByPolicingPackets_Type = Counter64
_CsqModuleDropByPolicingPackets_Object = MibTableColumn
csqModuleDropByPolicingPackets = _CsqModuleDropByPolicingPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 2, 1, 1),
    _CsqModuleDropByPolicingPackets_Type()
)
csqModuleDropByPolicingPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleDropByPolicingPackets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleDropByPolicingPackets.setDescription("The number of packets that have been dropped due to policing.")
_CsqModuleTosChangedIpPackets_Type = Counter64
_CsqModuleTosChangedIpPackets_Object = MibTableColumn
csqModuleTosChangedIpPackets = _CsqModuleTosChangedIpPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 2, 1, 2),
    _CsqModuleTosChangedIpPackets_Type()
)
csqModuleTosChangedIpPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleTosChangedIpPackets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleTosChangedIpPackets.setDescription("The number of IP packets that have the ToS value changed due to policing.")
_CsqModuleCosChangedIpPackets_Type = Counter64
_CsqModuleCosChangedIpPackets_Object = MibTableColumn
csqModuleCosChangedIpPackets = _CsqModuleCosChangedIpPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 2, 1, 3),
    _CsqModuleCosChangedIpPackets_Type()
)
csqModuleCosChangedIpPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleCosChangedIpPackets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleCosChangedIpPackets.setDescription("The number of IP packets that have the CoS value changed due to policing.")
_CsqModuleCosChangedNonIpPackets_Type = Counter64
_CsqModuleCosChangedNonIpPackets_Object = MibTableColumn
csqModuleCosChangedNonIpPackets = _CsqModuleCosChangedNonIpPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 2, 1, 4),
    _CsqModuleCosChangedNonIpPackets_Type()
)
csqModuleCosChangedNonIpPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleCosChangedNonIpPackets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleCosChangedNonIpPackets.setDescription("The number of non IP packets that have the CoS value changed due to policing.")
_CsqModuleExpChangedMplsPackets_Type = Counter64
_CsqModuleExpChangedMplsPackets_Object = MibTableColumn
csqModuleExpChangedMplsPackets = _CsqModuleExpChangedMplsPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 2, 1, 5),
    _CsqModuleExpChangedMplsPackets_Type()
)
csqModuleExpChangedMplsPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleExpChangedMplsPackets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleExpChangedMplsPackets.setDescription("The number of MPLS packets have the EXP value change due to policing.")
_CsqModuleStatsExtTable_Object = MibTable
csqModuleStatsExtTable = _CsqModuleStatsExtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3)
)
if mibBuilder.loadTexts:
    csqModuleStatsExtTable.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleStatsExtTable.setDescription("This table describes additional QoS statistics counters per module that is capable of providing this information. Such module is identified by the entPhysicalIndex in ENTITY-MIB.")
_CsqModuleStatsExtEntry_Object = MibTableRow
csqModuleStatsExtEntry = _CsqModuleStatsExtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1)
)
csqModuleStatsExtEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    csqModuleStatsExtEntry.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleStatsExtEntry.setDescription("Each entry contains additional per-module (entPhysicalIndex) QoS statistics.")
_CsqModuleTunnelEncapPackets_Type = Counter32
_CsqModuleTunnelEncapPackets_Object = MibTableColumn
csqModuleTunnelEncapPackets = _CsqModuleTunnelEncapPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 1),
    _CsqModuleTunnelEncapPackets_Type()
)
csqModuleTunnelEncapPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleTunnelEncapPackets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleTunnelEncapPackets.setDescription("The total number of tunnel encapsulated packets.")
_CsqModuleTunnelDecapPackets_Type = Counter32
_CsqModuleTunnelDecapPackets_Object = MibTableColumn
csqModuleTunnelDecapPackets = _CsqModuleTunnelDecapPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 2),
    _CsqModuleTunnelDecapPackets_Type()
)
csqModuleTunnelDecapPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleTunnelDecapPackets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleTunnelDecapPackets.setDescription("The total number of tunnel decapsulated packets.")
_CsqModuleDropByPolicingInOctets_Type = Counter64
_CsqModuleDropByPolicingInOctets_Object = MibTableColumn
csqModuleDropByPolicingInOctets = _CsqModuleDropByPolicingInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 3),
    _CsqModuleDropByPolicingInOctets_Type()
)
csqModuleDropByPolicingInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleDropByPolicingInOctets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleDropByPolicingInOctets.setDescription("The total number of ingress octets which are dropped due to policing.")
_CsqModuleDropByPolicingOutOctets_Type = Counter64
_CsqModuleDropByPolicingOutOctets_Object = MibTableColumn
csqModuleDropByPolicingOutOctets = _CsqModuleDropByPolicingOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 4),
    _CsqModuleDropByPolicingOutOctets_Type()
)
csqModuleDropByPolicingOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleDropByPolicingOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleDropByPolicingOutOctets.setDescription("The total number of egress octets which are dropped due to policing.")
_CsqModuleFwdByPolicingInPackets_Type = Counter32
_CsqModuleFwdByPolicingInPackets_Object = MibTableColumn
csqModuleFwdByPolicingInPackets = _CsqModuleFwdByPolicingInPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 5),
    _CsqModuleFwdByPolicingInPackets_Type()
)
csqModuleFwdByPolicingInPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleFwdByPolicingInPackets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleFwdByPolicingInPackets.setDescription("The total number of policed ingress packets which are forwarded.")
_CsqModuleFwdByPolicingInOctets_Type = Counter64
_CsqModuleFwdByPolicingInOctets_Object = MibTableColumn
csqModuleFwdByPolicingInOctets = _CsqModuleFwdByPolicingInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 6),
    _CsqModuleFwdByPolicingInOctets_Type()
)
csqModuleFwdByPolicingInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleFwdByPolicingInOctets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleFwdByPolicingInOctets.setDescription("The total number of policed ingress octets which are forwarded.")
_CsqModuleFwdByPolicingOutPackets_Type = Counter32
_CsqModuleFwdByPolicingOutPackets_Object = MibTableColumn
csqModuleFwdByPolicingOutPackets = _CsqModuleFwdByPolicingOutPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 7),
    _CsqModuleFwdByPolicingOutPackets_Type()
)
csqModuleFwdByPolicingOutPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleFwdByPolicingOutPackets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleFwdByPolicingOutPackets.setDescription("The total number of policed egress packets which are forwarded.")
_CsqModuleFwdByPolicingOutOctets_Type = Counter64
_CsqModuleFwdByPolicingOutOctets_Object = MibTableColumn
csqModuleFwdByPolicingOutOctets = _CsqModuleFwdByPolicingOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 8),
    _CsqModuleFwdByPolicingOutOctets_Type()
)
csqModuleFwdByPolicingOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleFwdByPolicingOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleFwdByPolicingOutOctets.setDescription("The total number of policed egress octets which are forwarded.")
_CsqModuleHighExceedInPackets_Type = Counter32
_CsqModuleHighExceedInPackets_Object = MibTableColumn
csqModuleHighExceedInPackets = _CsqModuleHighExceedInPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 9),
    _CsqModuleHighExceedInPackets_Type()
)
csqModuleHighExceedInPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleHighExceedInPackets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleHighExceedInPackets.setDescription("The total number of ingress packets exceeding the high level policing rate.")
_CsqModuleHighExceedInOctets_Type = Counter64
_CsqModuleHighExceedInOctets_Object = MibTableColumn
csqModuleHighExceedInOctets = _CsqModuleHighExceedInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 10),
    _CsqModuleHighExceedInOctets_Type()
)
csqModuleHighExceedInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleHighExceedInOctets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleHighExceedInOctets.setDescription("The total number of ingress octets exceeding the high level policing rate.")
_CsqModuleHighExceedOutPackets_Type = Counter32
_CsqModuleHighExceedOutPackets_Object = MibTableColumn
csqModuleHighExceedOutPackets = _CsqModuleHighExceedOutPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 11),
    _CsqModuleHighExceedOutPackets_Type()
)
csqModuleHighExceedOutPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleHighExceedOutPackets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleHighExceedOutPackets.setDescription("The total number of egress packets exceeding the high level policing rate.")
_CsqModuleHighExceedOutOctets_Type = Counter64
_CsqModuleHighExceedOutOctets_Object = MibTableColumn
csqModuleHighExceedOutOctets = _CsqModuleHighExceedOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 12),
    _CsqModuleHighExceedOutOctets_Type()
)
csqModuleHighExceedOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleHighExceedOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleHighExceedOutOctets.setDescription("The total number of egress octets exceeding the high level policing rate.")
_CsqModuleLowExceedInPackets_Type = Counter32
_CsqModuleLowExceedInPackets_Object = MibTableColumn
csqModuleLowExceedInPackets = _CsqModuleLowExceedInPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 13),
    _CsqModuleLowExceedInPackets_Type()
)
csqModuleLowExceedInPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleLowExceedInPackets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleLowExceedInPackets.setDescription("The total number of ingress packets exceeding the low level policing rate.")
_CsqModuleLowExceedInOctets_Type = Counter64
_CsqModuleLowExceedInOctets_Object = MibTableColumn
csqModuleLowExceedInOctets = _CsqModuleLowExceedInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 14),
    _CsqModuleLowExceedInOctets_Type()
)
csqModuleLowExceedInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleLowExceedInOctets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleLowExceedInOctets.setDescription("The total number of ingress octets exceeding the low level policing rate.")
_CsqModuleLowExceedOutPackets_Type = Counter32
_CsqModuleLowExceedOutPackets_Object = MibTableColumn
csqModuleLowExceedOutPackets = _CsqModuleLowExceedOutPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 15),
    _CsqModuleLowExceedOutPackets_Type()
)
csqModuleLowExceedOutPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleLowExceedOutPackets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleLowExceedOutPackets.setDescription("The total number of egress packets exceeding the low level policing rate.")
_CsqModuleLowExceedOutOctets_Type = Counter64
_CsqModuleLowExceedOutOctets_Object = MibTableColumn
csqModuleLowExceedOutOctets = _CsqModuleLowExceedOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 16),
    _CsqModuleLowExceedOutOctets_Type()
)
csqModuleLowExceedOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleLowExceedOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleLowExceedOutOctets.setDescription("The total number of egress octets exceeding the low level policing rate.")
_CsqModuleDropByAggPolicerInPackets_Type = Counter32
_CsqModuleDropByAggPolicerInPackets_Object = MibTableColumn
csqModuleDropByAggPolicerInPackets = _CsqModuleDropByAggPolicerInPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 17),
    _CsqModuleDropByAggPolicerInPackets_Type()
)
csqModuleDropByAggPolicerInPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleDropByAggPolicerInPackets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleDropByAggPolicerInPackets.setDescription("The total number of ingress packets which are dropped by aggregate policers.")
_CsqModuleDropByAggPolicerInOctets_Type = Counter64
_CsqModuleDropByAggPolicerInOctets_Object = MibTableColumn
csqModuleDropByAggPolicerInOctets = _CsqModuleDropByAggPolicerInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 18),
    _CsqModuleDropByAggPolicerInOctets_Type()
)
csqModuleDropByAggPolicerInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleDropByAggPolicerInOctets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleDropByAggPolicerInOctets.setDescription("The total number of ingress octets which are dropped by aggregate policer.")
_CsqModuleDropByAggPolicerOutPackets_Type = Counter32
_CsqModuleDropByAggPolicerOutPackets_Object = MibTableColumn
csqModuleDropByAggPolicerOutPackets = _CsqModuleDropByAggPolicerOutPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 19),
    _CsqModuleDropByAggPolicerOutPackets_Type()
)
csqModuleDropByAggPolicerOutPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleDropByAggPolicerOutPackets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleDropByAggPolicerOutPackets.setDescription("The total number of egress packets which are dropped by aggregate policers.")
_CsqModuleDropByAggPolicerOutOctets_Type = Counter64
_CsqModuleDropByAggPolicerOutOctets_Object = MibTableColumn
csqModuleDropByAggPolicerOutOctets = _CsqModuleDropByAggPolicerOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 20),
    _CsqModuleDropByAggPolicerOutOctets_Type()
)
csqModuleDropByAggPolicerOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleDropByAggPolicerOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleDropByAggPolicerOutOctets.setDescription("The total number of egress octets which are dropped by aggregate policers.")
_CsqModuleFwdByAggPolicerInPackets_Type = Counter32
_CsqModuleFwdByAggPolicerInPackets_Object = MibTableColumn
csqModuleFwdByAggPolicerInPackets = _CsqModuleFwdByAggPolicerInPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 21),
    _CsqModuleFwdByAggPolicerInPackets_Type()
)
csqModuleFwdByAggPolicerInPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleFwdByAggPolicerInPackets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleFwdByAggPolicerInPackets.setDescription("The total number of ingress packets which are forwarded by aggregate policers.")
_CsqModuleFwdByAggPolicerInOctets_Type = Counter64
_CsqModuleFwdByAggPolicerInOctets_Object = MibTableColumn
csqModuleFwdByAggPolicerInOctets = _CsqModuleFwdByAggPolicerInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 22),
    _CsqModuleFwdByAggPolicerInOctets_Type()
)
csqModuleFwdByAggPolicerInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleFwdByAggPolicerInOctets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleFwdByAggPolicerInOctets.setDescription("The total number of ingress octets which are forwarded by aggregate policers.")
_CsqModuleFwdByAggPolicerOutPackets_Type = Counter32
_CsqModuleFwdByAggPolicerOutPackets_Object = MibTableColumn
csqModuleFwdByAggPolicerOutPackets = _CsqModuleFwdByAggPolicerOutPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 23),
    _CsqModuleFwdByAggPolicerOutPackets_Type()
)
csqModuleFwdByAggPolicerOutPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleFwdByAggPolicerOutPackets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleFwdByAggPolicerOutPackets.setDescription("The total number of egress packets which are forwarded by aggregate policers.")
_CsqModuleFwdByAggPolicerOutOctets_Type = Counter64
_CsqModuleFwdByAggPolicerOutOctets_Object = MibTableColumn
csqModuleFwdByAggPolicerOutOctets = _CsqModuleFwdByAggPolicerOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 24),
    _CsqModuleFwdByAggPolicerOutOctets_Type()
)
csqModuleFwdByAggPolicerOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleFwdByAggPolicerOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleFwdByAggPolicerOutOctets.setDescription("The total number of egress octets which are forwarded by aggregate policers.")
_CsqModuleAggHighExceedInPackets_Type = Counter32
_CsqModuleAggHighExceedInPackets_Object = MibTableColumn
csqModuleAggHighExceedInPackets = _CsqModuleAggHighExceedInPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 25),
    _CsqModuleAggHighExceedInPackets_Type()
)
csqModuleAggHighExceedInPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleAggHighExceedInPackets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleAggHighExceedInPackets.setDescription("The total number of ingress packets (policed by aggregate policers) exceeding the high level policing rate.")
_CsqModuleAggHighExceedInOctets_Type = Counter64
_CsqModuleAggHighExceedInOctets_Object = MibTableColumn
csqModuleAggHighExceedInOctets = _CsqModuleAggHighExceedInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 26),
    _CsqModuleAggHighExceedInOctets_Type()
)
csqModuleAggHighExceedInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleAggHighExceedInOctets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleAggHighExceedInOctets.setDescription("The total number of ingress octets (policed by aggregate policers) exceeding the high level policing rate.")
_CsqModuleAggHighExceedOutPackets_Type = Counter32
_CsqModuleAggHighExceedOutPackets_Object = MibTableColumn
csqModuleAggHighExceedOutPackets = _CsqModuleAggHighExceedOutPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 27),
    _CsqModuleAggHighExceedOutPackets_Type()
)
csqModuleAggHighExceedOutPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleAggHighExceedOutPackets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleAggHighExceedOutPackets.setDescription("The total number of egress packets (policed by aggregate policers) exceeding the high level policing rate.")
_CsqModuleAggHighExceedOutOctets_Type = Counter64
_CsqModuleAggHighExceedOutOctets_Object = MibTableColumn
csqModuleAggHighExceedOutOctets = _CsqModuleAggHighExceedOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 28),
    _CsqModuleAggHighExceedOutOctets_Type()
)
csqModuleAggHighExceedOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleAggHighExceedOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleAggHighExceedOutOctets.setDescription("The total number of egress octets (policed by aggregate policers) exceeding the high level policing rate.")
_CsqModuleAggLowExceedInPackets_Type = Counter32
_CsqModuleAggLowExceedInPackets_Object = MibTableColumn
csqModuleAggLowExceedInPackets = _CsqModuleAggLowExceedInPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 29),
    _CsqModuleAggLowExceedInPackets_Type()
)
csqModuleAggLowExceedInPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleAggLowExceedInPackets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleAggLowExceedInPackets.setDescription("The total number of ingress packets (policed by aggregate policers) exceeding the low level policing rate.")
_CsqModuleAggLowExceedInOctets_Type = Counter64
_CsqModuleAggLowExceedInOctets_Object = MibTableColumn
csqModuleAggLowExceedInOctets = _CsqModuleAggLowExceedInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 30),
    _CsqModuleAggLowExceedInOctets_Type()
)
csqModuleAggLowExceedInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleAggLowExceedInOctets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleAggLowExceedInOctets.setDescription("The total number of ingress octets (policed by aggregate policers) exceeding the low level policing rate.")
_CsqModuleAggLowExceedOutPackets_Type = Counter32
_CsqModuleAggLowExceedOutPackets_Object = MibTableColumn
csqModuleAggLowExceedOutPackets = _CsqModuleAggLowExceedOutPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 31),
    _CsqModuleAggLowExceedOutPackets_Type()
)
csqModuleAggLowExceedOutPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleAggLowExceedOutPackets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleAggLowExceedOutPackets.setDescription("The total number of egress packets (policed by aggregate policers) exceeding the low level policing rate.")
_CsqModuleAggLowExceedOutOctets_Type = Counter64
_CsqModuleAggLowExceedOutOctets_Object = MibTableColumn
csqModuleAggLowExceedOutOctets = _CsqModuleAggLowExceedOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 32),
    _CsqModuleAggLowExceedOutOctets_Type()
)
csqModuleAggLowExceedOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleAggLowExceedOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleAggLowExceedOutOctets.setDescription("The total number of egress octets (policed by aggregate policers) exceeding the low level policing rate.")
_CsqModuleDropByNetflowInPackets_Type = Counter32
_CsqModuleDropByNetflowInPackets_Object = MibTableColumn
csqModuleDropByNetflowInPackets = _CsqModuleDropByNetflowInPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 33),
    _CsqModuleDropByNetflowInPackets_Type()
)
csqModuleDropByNetflowInPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleDropByNetflowInPackets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleDropByNetflowInPackets.setDescription("The total number of ingress packets which are dropped by the netflow feature.")
_CsqModuleDropByNetflowInOctets_Type = Counter64
_CsqModuleDropByNetflowInOctets_Object = MibTableColumn
csqModuleDropByNetflowInOctets = _CsqModuleDropByNetflowInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 34),
    _CsqModuleDropByNetflowInOctets_Type()
)
csqModuleDropByNetflowInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleDropByNetflowInOctets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleDropByNetflowInOctets.setDescription("The total number of ingress octets which are dropped by the netflow feature.")
_CsqModuleDropByNetflowOutPackets_Type = Counter32
_CsqModuleDropByNetflowOutPackets_Object = MibTableColumn
csqModuleDropByNetflowOutPackets = _CsqModuleDropByNetflowOutPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 35),
    _CsqModuleDropByNetflowOutPackets_Type()
)
csqModuleDropByNetflowOutPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleDropByNetflowOutPackets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleDropByNetflowOutPackets.setDescription("The total number of egress packets which are dropped by the netflow feature.")
_CsqModuleDropByNetflowOutOctets_Type = Counter64
_CsqModuleDropByNetflowOutOctets_Object = MibTableColumn
csqModuleDropByNetflowOutOctets = _CsqModuleDropByNetflowOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 36),
    _CsqModuleDropByNetflowOutOctets_Type()
)
csqModuleDropByNetflowOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleDropByNetflowOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleDropByNetflowOutOctets.setDescription("The total number of egress octets which are dropped by the netflow feature.")
_CsqModuleFwdByNetflowInPackets_Type = Counter32
_CsqModuleFwdByNetflowInPackets_Object = MibTableColumn
csqModuleFwdByNetflowInPackets = _CsqModuleFwdByNetflowInPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 37),
    _CsqModuleFwdByNetflowInPackets_Type()
)
csqModuleFwdByNetflowInPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleFwdByNetflowInPackets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleFwdByNetflowInPackets.setDescription("The total number of ingress packets which are forwarded by the netflow feature.")
_CsqModuleFwdByNetflowInOctets_Type = Counter64
_CsqModuleFwdByNetflowInOctets_Object = MibTableColumn
csqModuleFwdByNetflowInOctets = _CsqModuleFwdByNetflowInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 38),
    _CsqModuleFwdByNetflowInOctets_Type()
)
csqModuleFwdByNetflowInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleFwdByNetflowInOctets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleFwdByNetflowInOctets.setDescription("The total number of ingress octets which are forwarded by the netflow feature.")
_CsqModuleFwdByNetflowOutPackets_Type = Counter32
_CsqModuleFwdByNetflowOutPackets_Object = MibTableColumn
csqModuleFwdByNetflowOutPackets = _CsqModuleFwdByNetflowOutPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 39),
    _CsqModuleFwdByNetflowOutPackets_Type()
)
csqModuleFwdByNetflowOutPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleFwdByNetflowOutPackets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleFwdByNetflowOutPackets.setDescription("The total number of egress packets which are forwarded by the netflow feature.")
_CsqModuleFwdByNetflowOutOctets_Type = Counter64
_CsqModuleFwdByNetflowOutOctets_Object = MibTableColumn
csqModuleFwdByNetflowOutOctets = _CsqModuleFwdByNetflowOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 40),
    _CsqModuleFwdByNetflowOutOctets_Type()
)
csqModuleFwdByNetflowOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleFwdByNetflowOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleFwdByNetflowOutOctets.setDescription("The total number of egress octets which are forwarded by the netflow feature.")
_CsqModuleNetflowExceedInPackets_Type = Counter32
_CsqModuleNetflowExceedInPackets_Object = MibTableColumn
csqModuleNetflowExceedInPackets = _CsqModuleNetflowExceedInPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 41),
    _CsqModuleNetflowExceedInPackets_Type()
)
csqModuleNetflowExceedInPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleNetflowExceedInPackets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleNetflowExceedInPackets.setDescription("The total number of ingress packets exceeding the netflow policing rate.")
_CsqModuleNetflowExceedInOctets_Type = Counter64
_CsqModuleNetflowExceedInOctets_Object = MibTableColumn
csqModuleNetflowExceedInOctets = _CsqModuleNetflowExceedInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 42),
    _CsqModuleNetflowExceedInOctets_Type()
)
csqModuleNetflowExceedInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleNetflowExceedInOctets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleNetflowExceedInOctets.setDescription("The total number of ingress octets exceeding the netflow policing rate.")
_CsqModuleNetflowExceedOutPackets_Type = Counter32
_CsqModuleNetflowExceedOutPackets_Object = MibTableColumn
csqModuleNetflowExceedOutPackets = _CsqModuleNetflowExceedOutPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 43),
    _CsqModuleNetflowExceedOutPackets_Type()
)
csqModuleNetflowExceedOutPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleNetflowExceedOutPackets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleNetflowExceedOutPackets.setDescription("The total number of egress packets exceeding the netflow policing rate.")
_CsqModuleNetflowExceedOutOctets_Type = Counter64
_CsqModuleNetflowExceedOutOctets_Object = MibTableColumn
csqModuleNetflowExceedOutOctets = _CsqModuleNetflowExceedOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 44),
    _CsqModuleNetflowExceedOutOctets_Type()
)
csqModuleNetflowExceedOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleNetflowExceedOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleNetflowExceedOutOctets.setDescription("The total number of egress octets exceeding the netflow policing rate.")
_CsqModuleCosChangedPackets_Type = Counter32
_CsqModuleCosChangedPackets_Object = MibTableColumn
csqModuleCosChangedPackets = _CsqModuleCosChangedPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 45),
    _CsqModuleCosChangedPackets_Type()
)
csqModuleCosChangedPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleCosChangedPackets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleCosChangedPackets.setDescription("The number of packets (IP and non-IP) that have the CoS value changed due to policing.")
_CsqModuleTrafficClassChangedPackets_Type = Counter32
_CsqModuleTrafficClassChangedPackets_Object = MibTableColumn
csqModuleTrafficClassChangedPackets = _CsqModuleTrafficClassChangedPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 3, 1, 46),
    _CsqModuleTrafficClassChangedPackets_Type()
)
csqModuleTrafficClassChangedPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqModuleTrafficClassChangedPackets.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleTrafficClassChangedPackets.setDescription("The number of packets that have the Traffic Class changed due to policing")
_CsqIfStatsExtTable_Object = MibTable
csqIfStatsExtTable = _CsqIfStatsExtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 4)
)
if mibBuilder.loadTexts:
    csqIfStatsExtTable.setStatus("current")
if mibBuilder.loadTexts:
    csqIfStatsExtTable.setDescription("A table containing QoS statistics counters per QoS manageable interface.")
_CsqIfStatsExtEntry_Object = MibTableRow
csqIfStatsExtEntry = _CsqIfStatsExtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 4, 1)
)
csqIfStatsExtEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-SWITCH-QOS-MIB", "csqIfStatsDirection"),
)
if mibBuilder.loadTexts:
    csqIfStatsExtEntry.setStatus("current")
if mibBuilder.loadTexts:
    csqIfStatsExtEntry.setDescription("Each entry contains statistics, such as a drop BPDU packet counter, which are per interface (ifIndex), per direction.")
_CsqIfBpduDropPkts_Type = Counter64
_CsqIfBpduDropPkts_Object = MibTableColumn
csqIfBpduDropPkts = _CsqIfBpduDropPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 4, 1, 1),
    _CsqIfBpduDropPkts_Type()
)
csqIfBpduDropPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqIfBpduDropPkts.setStatus("current")
if mibBuilder.loadTexts:
    csqIfBpduDropPkts.setDescription("The total number of dropped BPDU packets.")
_CsqIfQosGroupStatsTable_Object = MibTable
csqIfQosGroupStatsTable = _CsqIfQosGroupStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 5)
)
if mibBuilder.loadTexts:
    csqIfQosGroupStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    csqIfQosGroupStatsTable.setDescription("A table containing QoS statistics counters on QoS manageable interfaces.")
_CsqIfQosGroupStatsEntry_Object = MibTableRow
csqIfQosGroupStatsEntry = _CsqIfQosGroupStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 5, 1)
)
csqIfQosGroupStatsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-SWITCH-QOS-MIB", "csqIfQosGroupStatsDirection"),
    (0, "CISCO-SWITCH-QOS-MIB", "csqIfQosGroupStatsGroupNumber"),
    (0, "CISCO-SWITCH-QOS-MIB", "csqIfQosGroupStatsType"),
)
if mibBuilder.loadTexts:
    csqIfQosGroupStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    csqIfQosGroupStatsEntry.setDescription("An entry contains a specific statistics, which are per interface (ifIndex), per traffic direction, per QoS group.")
_CsqIfQosGroupStatsDirection_Type = IfDirection
_CsqIfQosGroupStatsDirection_Object = MibTableColumn
csqIfQosGroupStatsDirection = _CsqIfQosGroupStatsDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 5, 1, 1),
    _CsqIfQosGroupStatsDirection_Type()
)
csqIfQosGroupStatsDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csqIfQosGroupStatsDirection.setStatus("current")
if mibBuilder.loadTexts:
    csqIfQosGroupStatsDirection.setDescription("This object indicates traffic direction.")
_CsqIfQosGroupStatsGroupNumber_Type = Unsigned32
_CsqIfQosGroupStatsGroupNumber_Object = MibTableColumn
csqIfQosGroupStatsGroupNumber = _CsqIfQosGroupStatsGroupNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 5, 1, 2),
    _CsqIfQosGroupStatsGroupNumber_Type()
)
csqIfQosGroupStatsGroupNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csqIfQosGroupStatsGroupNumber.setStatus("current")
if mibBuilder.loadTexts:
    csqIfQosGroupStatsGroupNumber.setDescription("This object indicates a specific QoS group on the interface.")
_CsqIfQosGroupStatsType_Type = QosStatsType
_CsqIfQosGroupStatsType_Object = MibTableColumn
csqIfQosGroupStatsType = _CsqIfQosGroupStatsType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 5, 1, 3),
    _CsqIfQosGroupStatsType_Type()
)
csqIfQosGroupStatsType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csqIfQosGroupStatsType.setStatus("current")
if mibBuilder.loadTexts:
    csqIfQosGroupStatsType.setDescription("This object indicates a specific statistics counter type.")
_CsqIfQosGroupStatsValue_Type = Counter64
_CsqIfQosGroupStatsValue_Object = MibTableColumn
csqIfQosGroupStatsValue = _CsqIfQosGroupStatsValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 5, 1, 4),
    _CsqIfQosGroupStatsValue_Type()
)
csqIfQosGroupStatsValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqIfQosGroupStatsValue.setStatus("current")
if mibBuilder.loadTexts:
    csqIfQosGroupStatsValue.setDescription("This object indicates the value of the specific statistics counter.")
_CsqIfPriGrpInBufUsageTable_Object = MibTable
csqIfPriGrpInBufUsageTable = _CsqIfPriGrpInBufUsageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 6)
)
if mibBuilder.loadTexts:
    csqIfPriGrpInBufUsageTable.setStatus("current")
if mibBuilder.loadTexts:
    csqIfPriGrpInBufUsageTable.setDescription("A table contains the utilization of the buffer allocated for a specific priority group on the ingress of the QoS manageable interfaces.")
_CsqIfPriGrpInBufUsageEntry_Object = MibTableRow
csqIfPriGrpInBufUsageEntry = _CsqIfPriGrpInBufUsageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 6, 1)
)
csqIfPriGrpInBufUsageEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-SWITCH-QOS-MIB", "csqIfPriGrpInBufUsageGrpNo"),
)
if mibBuilder.loadTexts:
    csqIfPriGrpInBufUsageEntry.setStatus("current")
if mibBuilder.loadTexts:
    csqIfPriGrpInBufUsageEntry.setDescription("An entry indicates the per interface per priority group buffer utilization on ingress direction. The unit of the value of each object is cell. A cell represents the number of bytes, which is indicated by scalar object csqServicePoolCellSize.")
_CsqIfPriGrpInBufUsageGrpNo_Type = Unsigned32
_CsqIfPriGrpInBufUsageGrpNo_Object = MibTableColumn
csqIfPriGrpInBufUsageGrpNo = _CsqIfPriGrpInBufUsageGrpNo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 6, 1, 1),
    _CsqIfPriGrpInBufUsageGrpNo_Type()
)
csqIfPriGrpInBufUsageGrpNo.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csqIfPriGrpInBufUsageGrpNo.setStatus("current")
if mibBuilder.loadTexts:
    csqIfPriGrpInBufUsageGrpNo.setDescription("This object indicates a specific priority group on the interface.")
_CsqIfPriGrpInBufUsageMinCount_Type = Unsigned32
_CsqIfPriGrpInBufUsageMinCount_Object = MibTableColumn
csqIfPriGrpInBufUsageMinCount = _CsqIfPriGrpInBufUsageMinCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 6, 1, 2),
    _CsqIfPriGrpInBufUsageMinCount_Type()
)
csqIfPriGrpInBufUsageMinCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqIfPriGrpInBufUsageMinCount.setStatus("current")
if mibBuilder.loadTexts:
    csqIfPriGrpInBufUsageMinCount.setDescription("This object indicates the current usage of cells used out of the minimum reserved buffer.")
_CsqIfPriGrpInBufUsageSharedCount_Type = Unsigned32
_CsqIfPriGrpInBufUsageSharedCount_Object = MibTableColumn
csqIfPriGrpInBufUsageSharedCount = _CsqIfPriGrpInBufUsageSharedCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 6, 1, 3),
    _CsqIfPriGrpInBufUsageSharedCount_Type()
)
csqIfPriGrpInBufUsageSharedCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqIfPriGrpInBufUsageSharedCount.setStatus("current")
if mibBuilder.loadTexts:
    csqIfPriGrpInBufUsageSharedCount.setDescription("This object indicates the current usage of cells used out of the shared pool.")
_CsqIfPriGrpInBufUsageHeadroomCount_Type = Unsigned32
_CsqIfPriGrpInBufUsageHeadroomCount_Object = MibTableColumn
csqIfPriGrpInBufUsageHeadroomCount = _CsqIfPriGrpInBufUsageHeadroomCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 6, 1, 4),
    _CsqIfPriGrpInBufUsageHeadroomCount_Type()
)
csqIfPriGrpInBufUsageHeadroomCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqIfPriGrpInBufUsageHeadroomCount.setStatus("current")
if mibBuilder.loadTexts:
    csqIfPriGrpInBufUsageHeadroomCount.setDescription("This object indicates current usage of cells out of the reserved headroom buffer. Headroom buffer is reserved to account for PFC control frame round trip delays.")
_CsqIfPriGrpInBufUsageGlobalHeadroomCount_Type = Unsigned32
_CsqIfPriGrpInBufUsageGlobalHeadroomCount_Object = MibTableColumn
csqIfPriGrpInBufUsageGlobalHeadroomCount = _CsqIfPriGrpInBufUsageGlobalHeadroomCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 6, 1, 5),
    _CsqIfPriGrpInBufUsageGlobalHeadroomCount_Type()
)
csqIfPriGrpInBufUsageGlobalHeadroomCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqIfPriGrpInBufUsageGlobalHeadroomCount.setStatus("current")
if mibBuilder.loadTexts:
    csqIfPriGrpInBufUsageGlobalHeadroomCount.setDescription("This object indicates current usage of cells out of the global headroom buffer. Global headroom buffer is reserved and shared across all interfaces.")
_CsqIfPriGrpInBufUsageSharedPeekCount_Type = Unsigned32
_CsqIfPriGrpInBufUsageSharedPeekCount_Object = MibTableColumn
csqIfPriGrpInBufUsageSharedPeekCount = _CsqIfPriGrpInBufUsageSharedPeekCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 6, 1, 6),
    _CsqIfPriGrpInBufUsageSharedPeekCount_Type()
)
csqIfPriGrpInBufUsageSharedPeekCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqIfPriGrpInBufUsageSharedPeekCount.setStatus("current")
if mibBuilder.loadTexts:
    csqIfPriGrpInBufUsageSharedPeekCount.setDescription("This object indicates peak usage of cells out of the shared pool.")
_CsqIfPriGrpInBufUsageHeadroomPeekCount_Type = Unsigned32
_CsqIfPriGrpInBufUsageHeadroomPeekCount_Object = MibTableColumn
csqIfPriGrpInBufUsageHeadroomPeekCount = _CsqIfPriGrpInBufUsageHeadroomPeekCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 6, 1, 7),
    _CsqIfPriGrpInBufUsageHeadroomPeekCount_Type()
)
csqIfPriGrpInBufUsageHeadroomPeekCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqIfPriGrpInBufUsageHeadroomPeekCount.setStatus("current")
if mibBuilder.loadTexts:
    csqIfPriGrpInBufUsageHeadroomPeekCount.setDescription("This object indicates peak usage of cells out of the reserved headroom buffer.")
_CsqSharedPoolUsageTable_Object = MibTable
csqSharedPoolUsageTable = _CsqSharedPoolUsageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 7)
)
if mibBuilder.loadTexts:
    csqSharedPoolUsageTable.setStatus("current")
if mibBuilder.loadTexts:
    csqSharedPoolUsageTable.setDescription("A table contains the utilization of the shared service pool in the system.")
_CsqSharedPoolUsageEntry_Object = MibTableRow
csqSharedPoolUsageEntry = _CsqSharedPoolUsageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 7, 1)
)
csqSharedPoolUsageEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-SWITCH-QOS-MIB", "csqSharedPoolUsageInstNo"),
    (0, "CISCO-SWITCH-QOS-MIB", "csqSharedPoolUsagePoolNo"),
)
if mibBuilder.loadTexts:
    csqSharedPoolUsageEntry.setStatus("current")
if mibBuilder.loadTexts:
    csqSharedPoolUsageEntry.setDescription("An entry indicates the utilization of an shared service pool on a particular physical device, which is identified by a specific module(indicated by entPhysicalIndex in ENTITY-MIB) and instance (indicated by csqSharedPoolUsageInstNo). The unit of the value of the objects is cell. A cell represents the number of bytes, which is indicated by scalar object csqServicePoolCellSize.")
_CsqSharedPoolUsageInstNo_Type = Unsigned32
_CsqSharedPoolUsageInstNo_Object = MibTableColumn
csqSharedPoolUsageInstNo = _CsqSharedPoolUsageInstNo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 7, 1, 1),
    _CsqSharedPoolUsageInstNo_Type()
)
csqSharedPoolUsageInstNo.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csqSharedPoolUsageInstNo.setStatus("current")
if mibBuilder.loadTexts:
    csqSharedPoolUsageInstNo.setDescription("This object indicates an arbitrary number which uniquely identifies the instance number of a specific internal device.")
_CsqSharedPoolUsagePoolNo_Type = Unsigned32
_CsqSharedPoolUsagePoolNo_Object = MibTableColumn
csqSharedPoolUsagePoolNo = _CsqSharedPoolUsagePoolNo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 7, 1, 2),
    _CsqSharedPoolUsagePoolNo_Type()
)
csqSharedPoolUsagePoolNo.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csqSharedPoolUsagePoolNo.setStatus("current")
if mibBuilder.loadTexts:
    csqSharedPoolUsagePoolNo.setDescription("This object indicates the service pool number.")
_CsqSharedPoolUsageUsed_Type = Unsigned32
_CsqSharedPoolUsageUsed_Object = MibTableColumn
csqSharedPoolUsageUsed = _CsqSharedPoolUsageUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 7, 1, 3),
    _CsqSharedPoolUsageUsed_Type()
)
csqSharedPoolUsageUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqSharedPoolUsageUsed.setStatus("current")
if mibBuilder.loadTexts:
    csqSharedPoolUsageUsed.setDescription("This object indicates the number of used cells in a shared pool.")
_CsqSharedPoolUsageRemain_Type = Unsigned32
_CsqSharedPoolUsageRemain_Object = MibTableColumn
csqSharedPoolUsageRemain = _CsqSharedPoolUsageRemain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 7, 1, 4),
    _CsqSharedPoolUsageRemain_Type()
)
csqSharedPoolUsageRemain.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqSharedPoolUsageRemain.setStatus("current")
if mibBuilder.loadTexts:
    csqSharedPoolUsageRemain.setDescription("This object indicates the remaining cells in a shared pool.")
_CsqSharedPoolUsagePeak_Type = Unsigned32
_CsqSharedPoolUsagePeak_Object = MibTableColumn
csqSharedPoolUsagePeak = _CsqSharedPoolUsagePeak_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 7, 1, 5),
    _CsqSharedPoolUsagePeak_Type()
)
csqSharedPoolUsagePeak.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqSharedPoolUsagePeak.setStatus("current")
if mibBuilder.loadTexts:
    csqSharedPoolUsagePeak.setDescription("This object indicates the peak used cells in a shared pool.")
_CsqSharedPoolUsageTotal_Type = Unsigned32
_CsqSharedPoolUsageTotal_Object = MibTableColumn
csqSharedPoolUsageTotal = _CsqSharedPoolUsageTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 7, 1, 6),
    _CsqSharedPoolUsageTotal_Type()
)
csqSharedPoolUsageTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqSharedPoolUsageTotal.setStatus("current")
if mibBuilder.loadTexts:
    csqSharedPoolUsageTotal.setDescription("This object indicates the total cells in a shared pool.")
_CsqSharedPoolUsageUsedTx_Type = Unsigned32
_CsqSharedPoolUsageUsedTx_Object = MibTableColumn
csqSharedPoolUsageUsedTx = _CsqSharedPoolUsageUsedTx_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 7, 1, 7),
    _CsqSharedPoolUsageUsedTx_Type()
)
csqSharedPoolUsageUsedTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqSharedPoolUsageUsedTx.setStatus("current")
if mibBuilder.loadTexts:
    csqSharedPoolUsageUsedTx.setDescription("This object indicates the number of used cells in a output shared pool.")
_CsqSharedPoolUsageRemainTx_Type = Unsigned32
_CsqSharedPoolUsageRemainTx_Object = MibTableColumn
csqSharedPoolUsageRemainTx = _CsqSharedPoolUsageRemainTx_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 7, 1, 8),
    _CsqSharedPoolUsageRemainTx_Type()
)
csqSharedPoolUsageRemainTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqSharedPoolUsageRemainTx.setStatus("current")
if mibBuilder.loadTexts:
    csqSharedPoolUsageRemainTx.setDescription("This object indicates the remaining cells in a output shared pool.")
_CsqSharedPoolUsagePeakTx_Type = Unsigned32
_CsqSharedPoolUsagePeakTx_Object = MibTableColumn
csqSharedPoolUsagePeakTx = _CsqSharedPoolUsagePeakTx_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 7, 1, 9),
    _CsqSharedPoolUsagePeakTx_Type()
)
csqSharedPoolUsagePeakTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqSharedPoolUsagePeakTx.setStatus("current")
if mibBuilder.loadTexts:
    csqSharedPoolUsagePeakTx.setDescription("This object indicates the peak used cells in a output shared pool.")
_CsqSharedPoolUsageTotalTx_Type = Unsigned32
_CsqSharedPoolUsageTotalTx_Object = MibTableColumn
csqSharedPoolUsageTotalTx = _CsqSharedPoolUsageTotalTx_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 7, 1, 10),
    _CsqSharedPoolUsageTotalTx_Type()
)
csqSharedPoolUsageTotalTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqSharedPoolUsageTotalTx.setStatus("current")
if mibBuilder.loadTexts:
    csqSharedPoolUsageTotalTx.setDescription("This object indicates the total cells in a output shared pool.")
_CsqSharedPoolUsageNameTx_Type = SnmpAdminString
_CsqSharedPoolUsageNameTx_Object = MibTableColumn
csqSharedPoolUsageNameTx = _CsqSharedPoolUsageNameTx_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 7, 1, 11),
    _CsqSharedPoolUsageNameTx_Type()
)
csqSharedPoolUsageNameTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqSharedPoolUsageNameTx.setStatus("current")
if mibBuilder.loadTexts:
    csqSharedPoolUsageNameTx.setDescription("Indicates the name of output shared pool.")
_CsqHwSharedPoolUsageTable_Object = MibTable
csqHwSharedPoolUsageTable = _CsqHwSharedPoolUsageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 8)
)
if mibBuilder.loadTexts:
    csqHwSharedPoolUsageTable.setStatus("current")
if mibBuilder.loadTexts:
    csqHwSharedPoolUsageTable.setDescription("A table contains the utilization of the shared service pool for internal devices of a specific physical entity that is capable of providing this information.")
_CsqHwSharedPoolUsageEntry_Object = MibTableRow
csqHwSharedPoolUsageEntry = _CsqHwSharedPoolUsageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 8, 1)
)
csqHwSharedPoolUsageEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-SWITCH-QOS-MIB", "csqHwSharedPoolDeviceId"),
    (0, "CISCO-SWITCH-QOS-MIB", "csqHwSharedPoolUsageInstNo"),
    (0, "CISCO-SWITCH-QOS-MIB", "csqHwSharedPoolStatsDirection"),
    (0, "CISCO-SWITCH-QOS-MIB", "csqHwSharedPoolStatsType"),
)
if mibBuilder.loadTexts:
    csqHwSharedPoolUsageEntry.setStatus("current")
if mibBuilder.loadTexts:
    csqHwSharedPoolUsageEntry.setDescription("An entry indicates the utilization of an shared service pool for an internal device on a particular physical device, which is identified by a specific module(indicated by entPhysicalIndex in ENTITY-MIB), device ID (indicated by csqHwSharedPoolDeviceId), traffic direction (indicated by csqHwSharedPoolStatsDirection), instance (indicated by csqHwSharedPoolUsageInstNo) and statistic type (indicated by csqHwSharedPoolStatsType). The unit of the value of the objects is cell. A cell represents the number of bytes, which is indicated by scalar object csqServicePoolCellSize.")


class _CsqHwSharedPoolDeviceId_Type(Integer32):
    """Custom type csqHwSharedPoolDeviceId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            1
        )
    )
    namedValues = NamedValues(
        ("northStar", 1)
    )


_CsqHwSharedPoolDeviceId_Type.__name__ = "Integer32"
_CsqHwSharedPoolDeviceId_Object = MibTableColumn
csqHwSharedPoolDeviceId = _CsqHwSharedPoolDeviceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 8, 1, 1),
    _CsqHwSharedPoolDeviceId_Type()
)
csqHwSharedPoolDeviceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csqHwSharedPoolDeviceId.setStatus("current")
if mibBuilder.loadTexts:
    csqHwSharedPoolDeviceId.setDescription("This object indicates an arbitrary number which uniquely identifies a specific internal device.")
_CsqHwSharedPoolUsageInstNo_Type = Unsigned32
_CsqHwSharedPoolUsageInstNo_Object = MibTableColumn
csqHwSharedPoolUsageInstNo = _CsqHwSharedPoolUsageInstNo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 8, 1, 2),
    _CsqHwSharedPoolUsageInstNo_Type()
)
csqHwSharedPoolUsageInstNo.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csqHwSharedPoolUsageInstNo.setStatus("current")
if mibBuilder.loadTexts:
    csqHwSharedPoolUsageInstNo.setDescription("This object indicates an arbitrary number which uniquely identifies the instance number of a specific internal device.")


class _CsqHwSharedPoolStatsDirection_Type(Integer32):
    """Custom type csqHwSharedPoolStatsDirection based on Integer32"""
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
        *(("inputStats_ingressStraight", 1),
          ("inputStats_ingressHairpin", 2),
          ("inputStats_egress", 3),
          ("outputStats_ingressStraight", 4),
          ("outputStats_ingressHairpin", 5),
          ("outputStats_egress", 6))
    )


_CsqHwSharedPoolStatsDirection_Type.__name__ = "Integer32"
_CsqHwSharedPoolStatsDirection_Object = MibTableColumn
csqHwSharedPoolStatsDirection = _CsqHwSharedPoolStatsDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 8, 1, 3),
    _CsqHwSharedPoolStatsDirection_Type()
)
csqHwSharedPoolStatsDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csqHwSharedPoolStatsDirection.setStatus("current")
if mibBuilder.loadTexts:
    csqHwSharedPoolStatsDirection.setDescription("This object indicates the flow direction of a specific traffic statistics.")


class _CsqHwSharedPoolStatsType_Type(Integer32):
    """Custom type csqHwSharedPoolStatsType based on Integer32"""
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
        *(("drop", 1),
          ("nodrop", 2),
          ("span", 3),
          ("sup", 4))
    )


_CsqHwSharedPoolStatsType_Type.__name__ = "Integer32"
_CsqHwSharedPoolStatsType_Object = MibTableColumn
csqHwSharedPoolStatsType = _CsqHwSharedPoolStatsType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 8, 1, 4),
    _CsqHwSharedPoolStatsType_Type()
)
csqHwSharedPoolStatsType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csqHwSharedPoolStatsType.setStatus("current")
if mibBuilder.loadTexts:
    csqHwSharedPoolStatsType.setDescription("This object indicates the specific traffic classification type for hardware shared pool. drop - droppable traffic class nodrop - no drop traffic class span - span traffic class sup - sup traffic class.")
_CsqHwSharedPoolUsageUsed_Type = Unsigned32
_CsqHwSharedPoolUsageUsed_Object = MibTableColumn
csqHwSharedPoolUsageUsed = _CsqHwSharedPoolUsageUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 8, 1, 5),
    _CsqHwSharedPoolUsageUsed_Type()
)
csqHwSharedPoolUsageUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqHwSharedPoolUsageUsed.setStatus("current")
if mibBuilder.loadTexts:
    csqHwSharedPoolUsageUsed.setDescription("This object indicates the number of used cells in a hardware shared pool.")
_CsqHwSharedPoolUsageRemain_Type = Unsigned32
_CsqHwSharedPoolUsageRemain_Object = MibTableColumn
csqHwSharedPoolUsageRemain = _CsqHwSharedPoolUsageRemain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 8, 1, 6),
    _CsqHwSharedPoolUsageRemain_Type()
)
csqHwSharedPoolUsageRemain.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqHwSharedPoolUsageRemain.setStatus("current")
if mibBuilder.loadTexts:
    csqHwSharedPoolUsageRemain.setDescription("This object indicates the remaining cells in a hardware shared pool.")
_CsqHwSharedPoolUsageShared_Type = Unsigned32
_CsqHwSharedPoolUsageShared_Object = MibTableColumn
csqHwSharedPoolUsageShared = _CsqHwSharedPoolUsageShared_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 8, 1, 7),
    _CsqHwSharedPoolUsageShared_Type()
)
csqHwSharedPoolUsageShared.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqHwSharedPoolUsageShared.setStatus("current")
if mibBuilder.loadTexts:
    csqHwSharedPoolUsageShared.setDescription("This object indicates the shared used cells in a hardware shared pool.")
_CsqHwSharedPoolUsageTotal_Type = Unsigned32
_CsqHwSharedPoolUsageTotal_Object = MibTableColumn
csqHwSharedPoolUsageTotal = _CsqHwSharedPoolUsageTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 5, 8, 1, 8),
    _CsqHwSharedPoolUsageTotal_Type()
)
csqHwSharedPoolUsageTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqHwSharedPoolUsageTotal.setStatus("current")
if mibBuilder.loadTexts:
    csqHwSharedPoolUsageTotal.setDescription("This object indicates the total cells in a hardware shared pool.")
_CsqPolicerUsage_ObjectIdentity = ObjectIdentity
csqPolicerUsage = _CsqPolicerUsage_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 6)
)
_CsqPolicerUsageTable_Object = MibTable
csqPolicerUsageTable = _CsqPolicerUsageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 6, 1)
)
if mibBuilder.loadTexts:
    csqPolicerUsageTable.setStatus("current")
if mibBuilder.loadTexts:
    csqPolicerUsageTable.setDescription("This table contains the usage of policers in the device.")
_CsqPolicerUsageEntry_Object = MibTableRow
csqPolicerUsageEntry = _CsqPolicerUsageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 6, 1, 1)
)
csqPolicerUsageEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-SWITCH-QOS-MIB", "csqPolicerType"),
)
if mibBuilder.loadTexts:
    csqPolicerUsageEntry.setStatus("current")
if mibBuilder.loadTexts:
    csqPolicerUsageEntry.setDescription("Each row contains the policer usage information for every module, denoted by its entPhysicalIndex, which is capable of providing this information.")
_CsqPolicerType_Type = QosPolicerType
_CsqPolicerType_Object = MibTableColumn
csqPolicerType = _CsqPolicerType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 6, 1, 1, 1),
    _CsqPolicerType_Type()
)
csqPolicerType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csqPolicerType.setStatus("current")
if mibBuilder.loadTexts:
    csqPolicerType.setDescription("This object indicates the policer type.")
_CsqPolicerUsed_Type = Unsigned32
_CsqPolicerUsed_Object = MibTableColumn
csqPolicerUsed = _CsqPolicerUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 6, 1, 1, 2),
    _CsqPolicerUsed_Type()
)
csqPolicerUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqPolicerUsed.setStatus("current")
if mibBuilder.loadTexts:
    csqPolicerUsed.setDescription("The number of policers that are currently used.")
_CsqPolicerTotal_Type = Unsigned32
_CsqPolicerTotal_Object = MibTableColumn
csqPolicerTotal = _CsqPolicerTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 6, 1, 1, 3),
    _CsqPolicerTotal_Type()
)
csqPolicerTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csqPolicerTotal.setStatus("current")
if mibBuilder.loadTexts:
    csqPolicerTotal.setDescription("The total number of policers.")
_CsqModule_ObjectIdentity = ObjectIdentity
csqModule = _CsqModule_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 7)
)
_CsqModuleDscpRewriteEnableTable_Object = MibTable
csqModuleDscpRewriteEnableTable = _CsqModuleDscpRewriteEnableTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 7, 1)
)
if mibBuilder.loadTexts:
    csqModuleDscpRewriteEnableTable.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleDscpRewriteEnableTable.setDescription("The table containing information of DSCP Rewrite Enable for each module. Such module is identified by the entPhysicalIndex in ENTITY-MIB. The value of each entry needs to be viewed in association with the global value, csqDscpRewriteEnable.")
_CsqModuleDscpRewriteEnableEntry_Object = MibTableRow
csqModuleDscpRewriteEnableEntry = _CsqModuleDscpRewriteEnableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 7, 1, 1)
)
csqModuleDscpRewriteEnableEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    csqModuleDscpRewriteEnableEntry.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleDscpRewriteEnableEntry.setDescription("An entry contains the configuration of DSCP Rewrite Enable Status for a DSCP Rewrite managable module. such module is of type entPhysicalClass module(9) in ENTITY-MIB. Entries are created by the agent at the system power-up or module insertion. Entries are deleted by the agent upon module removal.")
_CsqModuleDscpRewriteEnable_Type = TruthValue
_CsqModuleDscpRewriteEnable_Object = MibTableColumn
csqModuleDscpRewriteEnable = _CsqModuleDscpRewriteEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 1, 7, 1, 1, 1),
    _CsqModuleDscpRewriteEnable_Type()
)
csqModuleDscpRewriteEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csqModuleDscpRewriteEnable.setStatus("current")
if mibBuilder.loadTexts:
    csqModuleDscpRewriteEnable.setDescription("This object specifies whether DSCP rewrite is enabled on a particular module when the value of csqDscpRewriteEnable is set to 'true'. The value of this object has no effect (DSCP rewrite will be disabled on this module) when the value of csqDscpRewriteEnable is set to 'false'.")
_CiscoSwitchQosMIBConformance_ObjectIdentity = ObjectIdentity
ciscoSwitchQosMIBConformance = _CiscoSwitchQosMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2)
)
_CiscoSwitchQosMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoSwitchQosMIBCompliances = _CiscoSwitchQosMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 1)
)
_CiscoSwitchQosMIBGroups_ObjectIdentity = ObjectIdentity
ciscoSwitchQosMIBGroups = _CiscoSwitchQosMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 2)
)

# Managed Objects groups

ciscoSwitchQosMappingGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 2, 1)
)
ciscoSwitchQosMappingGroup.setObjects(
      *(("CISCO-SWITCH-QOS-MIB", "csqCosToDscpDscp"),
        ("CISCO-SWITCH-QOS-MIB", "csqIpPrecToDscpDscp"),
        ("CISCO-SWITCH-QOS-MIB", "csqExpToDscpDscp"),
        ("CISCO-SWITCH-QOS-MIB", "csqDscpMappingCos"),
        ("CISCO-SWITCH-QOS-MIB", "csqDscpMappingExp"),
        ("CISCO-SWITCH-QOS-MIB", "csqDscpMappingNormalBurstDscp"),
        ("CISCO-SWITCH-QOS-MIB", "csqDscpMappingMaxBurstDscp"))
)
if mibBuilder.loadTexts:
    ciscoSwitchQosMappingGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwitchQosMappingGroup.setDescription("A collection of objects which provides the QoS mapping information in the device.")

ciscoSwitchQosMutationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 2, 2)
)
ciscoSwitchQosMutationGroup.setObjects(
      *(("CISCO-SWITCH-QOS-MIB", "csqMaxCosMutationMap"),
        ("CISCO-SWITCH-QOS-MIB", "csqMaxDscpMutationMap"),
        ("CISCO-SWITCH-QOS-MIB", "csqMaxExpMutationMap"),
        ("CISCO-SWITCH-QOS-MIB", "csqCosMutationRowStatus"),
        ("CISCO-SWITCH-QOS-MIB", "csqDscpMutationRowStatus"),
        ("CISCO-SWITCH-QOS-MIB", "csqExpMutationRowStatus"),
        ("CISCO-SWITCH-QOS-MIB", "csqCosMutationToCos"),
        ("CISCO-SWITCH-QOS-MIB", "csqDscpMutationToDscp"),
        ("CISCO-SWITCH-QOS-MIB", "csqExpMutationToExp"),
        ("CISCO-SWITCH-QOS-MIB", "csqIfCosMutationMap"),
        ("CISCO-SWITCH-QOS-MIB", "csqIfDscpMutationMap"),
        ("CISCO-SWITCH-QOS-MIB", "csqIfExpMutationMap"),
        ("CISCO-SWITCH-QOS-MIB", "csqIfMutationRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoSwitchQosMutationGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwitchQosMutationGroup.setDescription("A collection of objects which provides the QoS mutation information in the device.")

ciscoSwitchQosIfConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 2, 3)
)
ciscoSwitchQosIfConfigGroup.setObjects(
      *(("CISCO-SWITCH-QOS-MIB", "csqIfDefaultCos"),
        ("CISCO-SWITCH-QOS-MIB", "csqIfTrustState"))
)
if mibBuilder.loadTexts:
    ciscoSwitchQosIfConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwitchQosIfConfigGroup.setDescription("A collection of object which provides QoS configuration at an interface.")

ciscoSwitchQosIfCosToQueueGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 2, 4)
)
ciscoSwitchQosIfCosToQueueGroup.setObjects(
      *(("CISCO-SWITCH-QOS-MIB", "csqIfCosToQueueQueueNumber"),
        ("CISCO-SWITCH-QOS-MIB", "csqIfCosToQueueThresholdNumber"))
)
if mibBuilder.loadTexts:
    ciscoSwitchQosIfCosToQueueGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwitchQosIfCosToQueueGroup.setDescription("A collection of objects which provides CoS assignment information at an interface.")

ciscoSwitchQosIfDropConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 2, 5)
)
ciscoSwitchQosIfDropConfigGroup.setObjects(
      *(("CISCO-SWITCH-QOS-MIB", "csqIfDropConfigDropAlgorithm"),
        ("CISCO-SWITCH-QOS-MIB", "csqIfDropConfigDropThreshold"),
        ("CISCO-SWITCH-QOS-MIB", "csqIfDropConfigMinWredThreshold"),
        ("CISCO-SWITCH-QOS-MIB", "csqIfDropConfigMaxWredThreshold"))
)
if mibBuilder.loadTexts:
    ciscoSwitchQosIfDropConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwitchQosIfDropConfigGroup.setDescription("A collection of objects which provides drop threshold information at an interface.")

ciscoSwitchQosIfQueueGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 2, 6)
)
ciscoSwitchQosIfQueueGroup.setObjects(
      *(("CISCO-SWITCH-QOS-MIB", "csqIfQueueWrrWeight"),
        ("CISCO-SWITCH-QOS-MIB", "csqIfQueueSizeWeight"),
        ("CISCO-SWITCH-QOS-MIB", "csqIfQueueStatsGranularity"))
)
if mibBuilder.loadTexts:
    ciscoSwitchQosIfQueueGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwitchQosIfQueueGroup.setDescription("A collection of objects which provides queue information at an interface.")

ciscoSwitchQosIfStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 2, 7)
)
ciscoSwitchQosIfStatsGroup.setObjects(
    ("CISCO-SWITCH-QOS-MIB", "csqIfStatsDropPkts")
)
if mibBuilder.loadTexts:
    ciscoSwitchQosIfStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwitchQosIfStatsGroup.setDescription("A collection of object which provides drop packets information at an interface.")

ciscoSwitchQosModuleStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 2, 8)
)
ciscoSwitchQosModuleStatsGroup.setObjects(
      *(("CISCO-SWITCH-QOS-MIB", "csqModuleDropByPolicingPackets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleTosChangedIpPackets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleCosChangedIpPackets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleCosChangedNonIpPackets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleExpChangedMplsPackets"))
)
if mibBuilder.loadTexts:
    ciscoSwitchQosModuleStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwitchQosModuleStatsGroup.setDescription("A collection of object which provides QoS statistics information at each QoS capable module.")

ciscoSwitchQosIfDscpAssignGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 2, 9)
)
ciscoSwitchQosIfDscpAssignGroup.setObjects(
      *(("CISCO-SWITCH-QOS-MIB", "csqIfDscpToQueueQueueNumber"),
        ("CISCO-SWITCH-QOS-MIB", "csqIfDscpToQueueThresholdNumber"))
)
if mibBuilder.loadTexts:
    ciscoSwitchQosIfDscpAssignGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwitchQosIfDscpAssignGroup.setDescription("A collection of objects which provides DSCP to queue assignment information at an interface.")

ciscoSwitchQosDscpRewriteGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 2, 10)
)
ciscoSwitchQosDscpRewriteGroup.setObjects(
    ("CISCO-SWITCH-QOS-MIB", "csqDscpRewriteEnable")
)
if mibBuilder.loadTexts:
    ciscoSwitchQosDscpRewriteGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwitchQosDscpRewriteGroup.setDescription("A collection of object which provides DSCP rewrite information.")

ciscoSwitchQosRedirectPolicingGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 2, 11)
)
ciscoSwitchQosRedirectPolicingGroup.setObjects(
    ("CISCO-SWITCH-QOS-MIB", "csqPoliceRedirectedTrafficEnable")
)
if mibBuilder.loadTexts:
    ciscoSwitchQosRedirectPolicingGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwitchQosRedirectPolicingGroup.setDescription("A collection of object which provides information on policing of ACL-redirected traffic.")

ciscoSwitchQosPortQueueingGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 2, 12)
)
ciscoSwitchQosPortQueueingGroup.setObjects(
    ("CISCO-SWITCH-QOS-MIB", "csqPortQueueingModeEnable")
)
if mibBuilder.loadTexts:
    ciscoSwitchQosPortQueueingGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwitchQosPortQueueingGroup.setDescription("A collection of object which provides information on port-queuing mode.")

ciscoSwitchQosMarkingStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 2, 13)
)
ciscoSwitchQosMarkingStatsGroup.setObjects(
    ("CISCO-SWITCH-QOS-MIB", "csqMarkingStatisticsEnable")
)
if mibBuilder.loadTexts:
    ciscoSwitchQosMarkingStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwitchQosMarkingStatsGroup.setDescription("A collection of object which provides information on marking statistics configuration.")

ciscoSwitchQosIfCCGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 2, 14)
)
ciscoSwitchQosIfCCGroup.setObjects(
    ("CISCO-SWITCH-QOS-MIB", "csqIfConsistencyCheckEnable")
)
if mibBuilder.loadTexts:
    ciscoSwitchQosIfCCGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwitchQosIfCCGroup.setDescription("A collection of object which provides information on interface consistency check configuration.")

ciscoSwitchQosIfModeConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 2, 15)
)
ciscoSwitchQosIfModeConfigGroup.setObjects(
    ("CISCO-SWITCH-QOS-MIB", "csqIfVlanBasedQosModeEnable")
)
if mibBuilder.loadTexts:
    ciscoSwitchQosIfModeConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwitchQosIfModeConfigGroup.setDescription("A collection of object which provides information on QoS mode configuration.")

ciscoSwitchQosPolicerUsageGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 2, 16)
)
ciscoSwitchQosPolicerUsageGroup.setObjects(
      *(("CISCO-SWITCH-QOS-MIB", "csqPolicerUsed"),
        ("CISCO-SWITCH-QOS-MIB", "csqPolicerTotal"))
)
if mibBuilder.loadTexts:
    ciscoSwitchQosPolicerUsageGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwitchQosPolicerUsageGroup.setDescription("A collection of objects which provides information on QoS policer usage.")

ciscoSwitchQosModuleStatsExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 2, 17)
)
ciscoSwitchQosModuleStatsExtGroup.setObjects(
      *(("CISCO-SWITCH-QOS-MIB", "csqModuleTunnelEncapPackets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleTunnelDecapPackets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleDropByPolicingInOctets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleDropByPolicingOutOctets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleFwdByPolicingInPackets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleFwdByPolicingOutPackets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleFwdByPolicingInOctets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleFwdByPolicingOutOctets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleHighExceedInPackets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleHighExceedOutPackets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleHighExceedInOctets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleHighExceedOutOctets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleLowExceedOutPackets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleLowExceedInPackets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleLowExceedInOctets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleLowExceedOutOctets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleDropByAggPolicerInPackets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleDropByAggPolicerOutPackets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleDropByAggPolicerInOctets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleDropByAggPolicerOutOctets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleFwdByAggPolicerInPackets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleFwdByAggPolicerOutPackets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleFwdByAggPolicerInOctets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleFwdByAggPolicerOutOctets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleAggHighExceedInPackets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleAggHighExceedOutPackets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleAggHighExceedInOctets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleAggHighExceedOutOctets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleAggLowExceedInPackets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleAggLowExceedOutPackets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleAggLowExceedInOctets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleAggLowExceedOutOctets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleDropByNetflowInPackets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleDropByNetflowOutPackets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleDropByNetflowInOctets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleDropByNetflowOutOctets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleFwdByNetflowInPackets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleFwdByNetflowOutPackets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleFwdByNetflowInOctets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleFwdByNetflowOutOctets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleNetflowExceedInPackets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleNetflowExceedOutPackets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleNetflowExceedInOctets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleNetflowExceedOutOctets"))
)
if mibBuilder.loadTexts:
    ciscoSwitchQosModuleStatsExtGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwitchQosModuleStatsExtGroup.setDescription("A collection of object which provides additional QoS statistics information at each QoS capable module.")

ciscoSwitchQosIfStatsExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 2, 18)
)
ciscoSwitchQosIfStatsExtGroup.setObjects(
    ("CISCO-SWITCH-QOS-MIB", "csqIfBpduDropPkts")
)
if mibBuilder.loadTexts:
    ciscoSwitchQosIfStatsExtGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwitchQosIfStatsExtGroup.setDescription("A collection of objects which provides additional interface QoS statistics information.")

ciscoSwitchQosModuleDscpRewriteGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 2, 19)
)
ciscoSwitchQosModuleDscpRewriteGroup.setObjects(
    ("CISCO-SWITCH-QOS-MIB", "csqModuleDscpRewriteEnable")
)
if mibBuilder.loadTexts:
    ciscoSwitchQosModuleDscpRewriteGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwitchQosModuleDscpRewriteGroup.setDescription("A collection of object which provides DSCP rewrite information for each module.")

ciscoSwitchQosModuleClassChangedGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 2, 20)
)
ciscoSwitchQosModuleClassChangedGroup.setObjects(
      *(("CISCO-SWITCH-QOS-MIB", "csqModuleCosChangedPackets"),
        ("CISCO-SWITCH-QOS-MIB", "csqModuleTrafficClassChangedPackets"))
)
if mibBuilder.loadTexts:
    ciscoSwitchQosModuleClassChangedGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwitchQosModuleClassChangedGroup.setDescription("A collection of object which provides CoS/Traffic Class changed packets count information for each module.")

ciscoSwitchQosTenGOnlyModeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 2, 21)
)
ciscoSwitchQosTenGOnlyModeGroup.setObjects(
    ("CISCO-SWITCH-QOS-MIB", "csqTenGOnlyMode")
)
if mibBuilder.loadTexts:
    ciscoSwitchQosTenGOnlyModeGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwitchQosTenGOnlyModeGroup.setDescription("A collection of object which provides 10Gigabit Ethernet only mode information.")

ciscoSwitchQosIfQueueModeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 2, 22)
)
ciscoSwitchQosIfQueueModeGroup.setObjects(
      *(("CISCO-SWITCH-QOS-MIB", "csqIfQueueModeCpb"),
        ("CISCO-SWITCH-QOS-MIB", "csqIfConfigQueueMode"))
)
if mibBuilder.loadTexts:
    ciscoSwitchQosIfQueueModeGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwitchQosIfQueueModeGroup.setDescription("A collection of object which provides queue mode information for each QoS capable interface.")

ciscoSwitchQosIfLanQueuingGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 2, 23)
)
ciscoSwitchQosIfLanQueuingGroup.setObjects(
      *(("CISCO-SWITCH-QOS-MIB", "csqIfQueueClassMapName"),
        ("CISCO-SWITCH-QOS-MIB", "csqIfIngressPolicyMap"),
        ("CISCO-SWITCH-QOS-MIB", "csqIfEgressPolicyMap"))
)
if mibBuilder.loadTexts:
    ciscoSwitchQosIfLanQueuingGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwitchQosIfLanQueuingGroup.setDescription("A collection of object which provides LAN queueing mapping information for each QoS capable interface.")

ciscoSwitchQosIfQueueBufferGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 2, 24)
)
ciscoSwitchQosIfQueueBufferGroup.setObjects(
    ("CISCO-SWITCH-QOS-MIB", "csqIfDropConfigQueueBuffer")
)
if mibBuilder.loadTexts:
    ciscoSwitchQosIfQueueBufferGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwitchQosIfQueueBufferGroup.setDescription("A collection of object which provides tail drop queue buffer information for each QoS capable interface.")

ciscoSwitchQosIfQueueSchedulingGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 2, 25)
)
ciscoSwitchQosIfQueueSchedulingGroup.setObjects(
      *(("CISCO-SWITCH-QOS-MIB", "csqIfQueueScheduling"),
        ("CISCO-SWITCH-QOS-MIB", "csqIfQueueSrrWeight"))
)
if mibBuilder.loadTexts:
    ciscoSwitchQosIfQueueSchedulingGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwitchQosIfQueueSchedulingGroup.setDescription("A collection of object which provides queue scheduling information for each QoS capable interface.")

ciscoSwitchQosIfQueueingGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 2, 26)
)
ciscoSwitchQosIfQueueingGroup.setObjects(
      *(("CISCO-SWITCH-QOS-MIB", "csqIfIngressQueueingEnable"),
        ("CISCO-SWITCH-QOS-MIB", "csqIfEgressQueueingEnable"),
        ("CISCO-SWITCH-QOS-MIB", "csqIfQueueingTrustState"))
)
if mibBuilder.loadTexts:
    ciscoSwitchQosIfQueueingGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwitchQosIfQueueingGroup.setDescription("A collection of object which provides queueing information for each QoS capable interface.")

ciscoSwitchQosIfQosGroupInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 2, 27)
)
ciscoSwitchQosIfQosGroupInfoGroup.setObjects(
      *(("CISCO-SWITCH-QOS-MIB", "csqIfQosGroupInfoQueueSize"),
        ("CISCO-SWITCH-QOS-MIB", "csqIfQosGroupInfoHwMTU"),
        ("CISCO-SWITCH-QOS-MIB", "csqIfQosGroupInfoMTU"),
        ("CISCO-SWITCH-QOS-MIB", "csqIfQosGroupInfoDropType"),
        ("CISCO-SWITCH-QOS-MIB", "csqIfQosGroupInfoResumeThresh"),
        ("CISCO-SWITCH-QOS-MIB", "csqIfQosGroupInfoPauseThresh"),
        ("CISCO-SWITCH-QOS-MIB", "csqIfQosGroupInfoScheduling"),
        ("CISCO-SWITCH-QOS-MIB", "csqIfQosGroupInfoBandwidth"),
        ("CISCO-SWITCH-QOS-MIB", "csqIfQosGroupInfoBandwidthUnits"))
)
if mibBuilder.loadTexts:
    ciscoSwitchQosIfQosGroupInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwitchQosIfQosGroupInfoGroup.setDescription("A collection of object which provides information for each QoS group on an interface.")

ciscoSwitchQosIfQosGroupStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 2, 28)
)
ciscoSwitchQosIfQosGroupStatsGroup.setObjects(
    ("CISCO-SWITCH-QOS-MIB", "csqIfQosGroupStatsValue")
)
if mibBuilder.loadTexts:
    ciscoSwitchQosIfQosGroupStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwitchQosIfQosGroupStatsGroup.setDescription("A collection of object which provides the statistics of each QoS group on an interface.")

ciscoSwitchQosIfPriGrpInBufUsageGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 2, 29)
)
ciscoSwitchQosIfPriGrpInBufUsageGroup.setObjects(
      *(("CISCO-SWITCH-QOS-MIB", "csqIfPriGrpInBufUsageMinCount"),
        ("CISCO-SWITCH-QOS-MIB", "csqIfPriGrpInBufUsageSharedCount"),
        ("CISCO-SWITCH-QOS-MIB", "csqIfPriGrpInBufUsageHeadroomCount"),
        ("CISCO-SWITCH-QOS-MIB", "csqIfPriGrpInBufUsageGlobalHeadroomCount"),
        ("CISCO-SWITCH-QOS-MIB", "csqIfPriGrpInBufUsageSharedPeekCount"),
        ("CISCO-SWITCH-QOS-MIB", "csqIfPriGrpInBufUsageHeadroomPeekCount"))
)
if mibBuilder.loadTexts:
    ciscoSwitchQosIfPriGrpInBufUsageGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwitchQosIfPriGrpInBufUsageGroup.setDescription("A collection of object which provides the statistics of each priority group on the interface.")

ciscoSwitchQosServicePoolUsageGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 2, 30)
)
ciscoSwitchQosServicePoolUsageGroup.setObjects(
      *(("CISCO-SWITCH-QOS-MIB", "csqSharedPoolUsageUsed"),
        ("CISCO-SWITCH-QOS-MIB", "csqSharedPoolUsageRemain"),
        ("CISCO-SWITCH-QOS-MIB", "csqSharedPoolUsagePeak"),
        ("CISCO-SWITCH-QOS-MIB", "csqSharedPoolUsageTotal"))
)
if mibBuilder.loadTexts:
    ciscoSwitchQosServicePoolUsageGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwitchQosServicePoolUsageGroup.setDescription("A collection of object which provides the statistics of each service pool.")

ciscoSwitchQosServicePoolCellSizeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 2, 31)
)
ciscoSwitchQosServicePoolCellSizeGroup.setObjects(
    ("CISCO-SWITCH-QOS-MIB", "csqServicePoolCellSize")
)
if mibBuilder.loadTexts:
    ciscoSwitchQosServicePoolCellSizeGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwitchQosServicePoolCellSizeGroup.setDescription("A collection of object which indicates the number of bytes for a service pool cell.")

ciscoSwitchQosIfQosGroupInfoShapeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 2, 32)
)
ciscoSwitchQosIfQosGroupInfoShapeGroup.setObjects(
      *(("CISCO-SWITCH-QOS-MIB", "csqIfQosGroupInfoShapeMinThresh"),
        ("CISCO-SWITCH-QOS-MIB", "csqIfQosGroupInfoShapeMaxThresh"),
        ("CISCO-SWITCH-QOS-MIB", "csqIfQosGroupInfoShapeUnits"))
)
if mibBuilder.loadTexts:
    ciscoSwitchQosIfQosGroupInfoShapeGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwitchQosIfQosGroupInfoShapeGroup.setDescription("A collection of object which provides shape information for each QoS group on an interface.")

ciscoSwitchQosHwServicePoolUsageGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 2, 33)
)
ciscoSwitchQosHwServicePoolUsageGroup.setObjects(
      *(("CISCO-SWITCH-QOS-MIB", "csqHwSharedPoolUsageUsed"),
        ("CISCO-SWITCH-QOS-MIB", "csqHwSharedPoolUsageRemain"),
        ("CISCO-SWITCH-QOS-MIB", "csqHwSharedPoolUsageShared"),
        ("CISCO-SWITCH-QOS-MIB", "csqHwSharedPoolUsageTotal"))
)
if mibBuilder.loadTexts:
    ciscoSwitchQosHwServicePoolUsageGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwitchQosHwServicePoolUsageGroup.setDescription("A collection of object which provides the statistics of each hardware service pool.")

ciscoSwitchQosServicePoolUsageTxGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 2, 34)
)
ciscoSwitchQosServicePoolUsageTxGroup.setObjects(
      *(("CISCO-SWITCH-QOS-MIB", "csqSharedPoolUsageUsedTx"),
        ("CISCO-SWITCH-QOS-MIB", "csqSharedPoolUsageRemainTx"),
        ("CISCO-SWITCH-QOS-MIB", "csqSharedPoolUsagePeakTx"),
        ("CISCO-SWITCH-QOS-MIB", "csqSharedPoolUsageTotalTx"),
        ("CISCO-SWITCH-QOS-MIB", "csqSharedPoolUsageNameTx"))
)
if mibBuilder.loadTexts:
    ciscoSwitchQosServicePoolUsageTxGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwitchQosServicePoolUsageTxGroup.setDescription("A collection of object which provides the statistics of each output service pool.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoSwitchQosMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 1, 1)
)
ciscoSwitchQosMIBCompliance.setObjects(
      *(("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfConfigGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfStatsGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosModuleStatsGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosPortQueueingGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosRedirectPolicingGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosDscpRewriteGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosMappingGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosMutationGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfCosToQueueGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfDscpAssignGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfDropConfigGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfQueueGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosMarkingStatsGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfModeConfigGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfCCGroup"))
)
if mibBuilder.loadTexts:
    ciscoSwitchQosMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSwitchQosMIBCompliance.setDescription("The compliance statement for the CISCO-SWITCH-QOS-MIB. This compliance is superceded by ciscoSwitchQosMIBComplianceRev2.")

ciscoSwitchQosMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 1, 2)
)
ciscoSwitchQosMIBComplianceRev2.setObjects(
      *(("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfConfigGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfStatsGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosModuleStatsGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosPortQueueingGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosRedirectPolicingGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosDscpRewriteGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosMappingGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosMutationGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfCosToQueueGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfDscpAssignGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfDropConfigGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfQueueGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosMarkingStatsGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfModeConfigGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfCCGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosPolicerUsageGroup"))
)
if mibBuilder.loadTexts:
    ciscoSwitchQosMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSwitchQosMIBComplianceRev2.setDescription("The compliance statement for the CISCO-SWITCH-QOS-MIB. This compliance is superceded by ciscoSwitchQosMIBComplianceRev3.")

ciscoSwitchQosMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 1, 3)
)
ciscoSwitchQosMIBComplianceRev3.setObjects(
      *(("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfConfigGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfStatsGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosModuleStatsGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosPortQueueingGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosRedirectPolicingGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosDscpRewriteGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosMappingGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosMutationGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfCosToQueueGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfDscpAssignGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfDropConfigGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfQueueGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosMarkingStatsGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfModeConfigGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfCCGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosPolicerUsageGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosModuleStatsExtGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfStatsExtGroup"))
)
if mibBuilder.loadTexts:
    ciscoSwitchQosMIBComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSwitchQosMIBComplianceRev3.setDescription("The compliance statement for the CISCO-SWITCH-QOS-MIB. This compliance is superceded by ciscoSwitchQosMIBComplianceRev4.")

ciscoSwitchQosMIBComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 1, 4)
)
ciscoSwitchQosMIBComplianceRev4.setObjects(
      *(("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfConfigGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfStatsGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosModuleStatsGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosPortQueueingGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosRedirectPolicingGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosDscpRewriteGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosMappingGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosMutationGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfCosToQueueGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfDscpAssignGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfDropConfigGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfQueueGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosMarkingStatsGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfModeConfigGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfCCGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosPolicerUsageGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosModuleStatsExtGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfStatsExtGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosModuleDscpRewriteGroup"))
)
if mibBuilder.loadTexts:
    ciscoSwitchQosMIBComplianceRev4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSwitchQosMIBComplianceRev4.setDescription("The compliance statement for the CISCO-SWITCH-QOS-MIB. This compliance is deprecated and superceded by ciscoSwitchQosMIBComplianceRev5.")

ciscoSwitchQosMIBComplianceRev5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 1, 5)
)
ciscoSwitchQosMIBComplianceRev5.setObjects(
      *(("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfConfigGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfStatsGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosModuleStatsGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosPortQueueingGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosRedirectPolicingGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosDscpRewriteGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosMappingGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosMutationGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfCosToQueueGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfDscpAssignGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfDropConfigGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfQueueGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosMarkingStatsGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfModeConfigGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfCCGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosPolicerUsageGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosModuleStatsExtGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfStatsExtGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosModuleDscpRewriteGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosModuleClassChangedGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosTenGOnlyModeGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfQueueModeGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfLanQueuingGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfQueueBufferGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfQueueSchedulingGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfQueueingGroup"))
)
if mibBuilder.loadTexts:
    ciscoSwitchQosMIBComplianceRev5.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSwitchQosMIBComplianceRev5.setDescription("The compliance statement for the CISCO-SWITCH-QOS-MIB.")

ciscoSwitchQosMIBComplianceRev6 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 1, 6)
)
ciscoSwitchQosMIBComplianceRev6.setObjects(
      *(("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfConfigGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfStatsGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosModuleStatsGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosPortQueueingGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosRedirectPolicingGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosDscpRewriteGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosMappingGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosMutationGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfCosToQueueGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfDscpAssignGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfDropConfigGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfQueueGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosMarkingStatsGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfModeConfigGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfCCGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosPolicerUsageGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosModuleStatsExtGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfStatsExtGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosModuleDscpRewriteGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosModuleClassChangedGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosTenGOnlyModeGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfQueueModeGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfLanQueuingGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfQueueBufferGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfQueueSchedulingGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfQueueingGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfQosGroupInfoGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfQosGroupStatsGroup"))
)
if mibBuilder.loadTexts:
    ciscoSwitchQosMIBComplianceRev6.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSwitchQosMIBComplianceRev6.setDescription("The compliance statement for the CISCO-SWITCH-QOS-MIB.")

ciscoSwitchQosMIBComplianceRev7 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 1, 7)
)
ciscoSwitchQosMIBComplianceRev7.setObjects(
      *(("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfConfigGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfStatsGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosModuleStatsGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosPortQueueingGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosRedirectPolicingGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosDscpRewriteGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosMappingGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosMutationGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfCosToQueueGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfDscpAssignGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfDropConfigGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfQueueGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosMarkingStatsGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfModeConfigGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfCCGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosPolicerUsageGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosModuleStatsExtGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfStatsExtGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosModuleDscpRewriteGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosModuleClassChangedGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosTenGOnlyModeGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfQueueModeGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfLanQueuingGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfQueueBufferGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfQueueSchedulingGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfQueueingGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfQosGroupInfoGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfQosGroupStatsGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfPriGrpInBufUsageGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosServicePoolUsageGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosServicePoolCellSizeGroup"))
)
if mibBuilder.loadTexts:
    ciscoSwitchQosMIBComplianceRev7.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSwitchQosMIBComplianceRev7.setDescription("The compliance statement for the CISCO-SWITCH-QOS-MIB.")

ciscoSwitchQosMIBComplianceRev8 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 580, 2, 1, 8)
)
ciscoSwitchQosMIBComplianceRev8.setObjects(
      *(("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfConfigGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfStatsGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosModuleStatsGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosPortQueueingGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosRedirectPolicingGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosDscpRewriteGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosMappingGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosMutationGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfCosToQueueGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfDscpAssignGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfDropConfigGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfQueueGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosMarkingStatsGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfModeConfigGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfCCGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosPolicerUsageGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosModuleStatsExtGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfStatsExtGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosModuleDscpRewriteGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosModuleClassChangedGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosTenGOnlyModeGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfQueueModeGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfLanQueuingGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfQueueBufferGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfQueueSchedulingGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfQueueingGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfQosGroupInfoGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfQosGroupStatsGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfPriGrpInBufUsageGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosServicePoolUsageGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosServicePoolCellSizeGroup"),
        ("CISCO-SWITCH-QOS-MIB", "ciscoSwitchQosIfQosGroupInfoShapeGroup"))
)
if mibBuilder.loadTexts:
    ciscoSwitchQosMIBComplianceRev8.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSwitchQosMIBComplianceRev8.setDescription("The compliance statement for the CISCO-SWITCH-QOS-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SWITCH-QOS-MIB",
    **{"QosStatsType": QosStatsType,
       "ciscoSwitchQosMIB": ciscoSwitchQosMIB,
       "ciscoSwitchQosMIBNotifs": ciscoSwitchQosMIBNotifs,
       "ciscoSwitchQosMIBObjects": ciscoSwitchQosMIBObjects,
       "csqGlobals": csqGlobals,
       "csqDscpRewriteEnable": csqDscpRewriteEnable,
       "csqPoliceRedirectedTrafficEnable": csqPoliceRedirectedTrafficEnable,
       "csqPortQueueingModeEnable": csqPortQueueingModeEnable,
       "csqMarkingStatisticsEnable": csqMarkingStatisticsEnable,
       "csqTenGOnlyMode": csqTenGOnlyMode,
       "csqServicePoolCellSize": csqServicePoolCellSize,
       "csqMappings": csqMappings,
       "csqCosToDscpTable": csqCosToDscpTable,
       "csqCosToDscpEntry": csqCosToDscpEntry,
       "csqCosToDscpCos": csqCosToDscpCos,
       "csqCosToDscpDscp": csqCosToDscpDscp,
       "csqIpPrecToDscpTable": csqIpPrecToDscpTable,
       "csqIpPrecToDscpEntry": csqIpPrecToDscpEntry,
       "csqIpPrecToDscpIpPrec": csqIpPrecToDscpIpPrec,
       "csqIpPrecToDscpDscp": csqIpPrecToDscpDscp,
       "csqExpToDscpTable": csqExpToDscpTable,
       "csqExpToDscpEntry": csqExpToDscpEntry,
       "csqExpToDscpExp": csqExpToDscpExp,
       "csqExpToDscpDscp": csqExpToDscpDscp,
       "csqDscpMappingTable": csqDscpMappingTable,
       "csqDscpMappingEntry": csqDscpMappingEntry,
       "csqDscpMappingDscp": csqDscpMappingDscp,
       "csqDscpMappingCos": csqDscpMappingCos,
       "csqDscpMappingExp": csqDscpMappingExp,
       "csqDscpMappingNormalBurstDscp": csqDscpMappingNormalBurstDscp,
       "csqDscpMappingMaxBurstDscp": csqDscpMappingMaxBurstDscp,
       "csqMutations": csqMutations,
       "csqMaxCosMutationMap": csqMaxCosMutationMap,
       "csqCosMutationTable": csqCosMutationTable,
       "csqCosMutationEntry": csqCosMutationEntry,
       "csqCosMutationMapName": csqCosMutationMapName,
       "csqCosMutationRowStatus": csqCosMutationRowStatus,
       "csqCosMutationMappingTable": csqCosMutationMappingTable,
       "csqCosMutationMappingEntry": csqCosMutationMappingEntry,
       "csqCosMutationFromCos": csqCosMutationFromCos,
       "csqCosMutationToCos": csqCosMutationToCos,
       "csqMaxDscpMutationMap": csqMaxDscpMutationMap,
       "csqDscpMutationTable": csqDscpMutationTable,
       "csqDscpMutationEntry": csqDscpMutationEntry,
       "csqDscpMutationMapName": csqDscpMutationMapName,
       "csqDscpMutationRowStatus": csqDscpMutationRowStatus,
       "csqDscpMutationMappingTable": csqDscpMutationMappingTable,
       "csqDscpMutationMappingEntry": csqDscpMutationMappingEntry,
       "csqDscpMutationFromDscp": csqDscpMutationFromDscp,
       "csqDscpMutationToDscp": csqDscpMutationToDscp,
       "csqMaxExpMutationMap": csqMaxExpMutationMap,
       "csqExpMutationTable": csqExpMutationTable,
       "csqExpMutationEntry": csqExpMutationEntry,
       "csqExpMutationMapName": csqExpMutationMapName,
       "csqExpMutationRowStatus": csqExpMutationRowStatus,
       "csqExpMutationMappingTable": csqExpMutationMappingTable,
       "csqExpMutationMappingEntry": csqExpMutationMappingEntry,
       "csqExpMutationFromExp": csqExpMutationFromExp,
       "csqExpMutationToExp": csqExpMutationToExp,
       "csqIfMutationConfigTable": csqIfMutationConfigTable,
       "csqIfMutationConfigEntry": csqIfMutationConfigEntry,
       "csqIfCosMutationMap": csqIfCosMutationMap,
       "csqIfDscpMutationMap": csqIfDscpMutationMap,
       "csqIfExpMutationMap": csqIfExpMutationMap,
       "csqIfMutationRowStatus": csqIfMutationRowStatus,
       "csqInterface": csqInterface,
       "csqIfConfigTable": csqIfConfigTable,
       "csqIfConfigEntry": csqIfConfigEntry,
       "csqIfDefaultCos": csqIfDefaultCos,
       "csqIfTrustState": csqIfTrustState,
       "csqIfQueueModeCpb": csqIfQueueModeCpb,
       "csqIfConfigQueueMode": csqIfConfigQueueMode,
       "csqIfIngressPolicyMap": csqIfIngressPolicyMap,
       "csqIfEgressPolicyMap": csqIfEgressPolicyMap,
       "csqIfIngressQueueingEnable": csqIfIngressQueueingEnable,
       "csqIfEgressQueueingEnable": csqIfEgressQueueingEnable,
       "csqIfQueueingTrustState": csqIfQueueingTrustState,
       "csqIfCosToQueueTable": csqIfCosToQueueTable,
       "csqIfCosToQueueEntry": csqIfCosToQueueEntry,
       "csqIfCosToQueueDirection": csqIfCosToQueueDirection,
       "csqIfCosToQueueCos": csqIfCosToQueueCos,
       "csqIfCosToQueueQueueNumber": csqIfCosToQueueQueueNumber,
       "csqIfCosToQueueThresholdNumber": csqIfCosToQueueThresholdNumber,
       "csqIfDscpToQueueTable": csqIfDscpToQueueTable,
       "csqIfDscpToQueueEntry": csqIfDscpToQueueEntry,
       "csqIfDscpToQueueDirection": csqIfDscpToQueueDirection,
       "csqIfDscpToQueueDscp": csqIfDscpToQueueDscp,
       "csqIfDscpToQueueQueueNumber": csqIfDscpToQueueQueueNumber,
       "csqIfDscpToQueueThresholdNumber": csqIfDscpToQueueThresholdNumber,
       "csqIfDropConfigTable": csqIfDropConfigTable,
       "csqIfDropConfigEntry": csqIfDropConfigEntry,
       "csqIfDropConfigDirection": csqIfDropConfigDirection,
       "csqIfDropConfigQueueIndex": csqIfDropConfigQueueIndex,
       "csqIfDropConfigThresholdIndex": csqIfDropConfigThresholdIndex,
       "csqIfDropConfigDropAlgorithm": csqIfDropConfigDropAlgorithm,
       "csqIfDropConfigDropThreshold": csqIfDropConfigDropThreshold,
       "csqIfDropConfigMinWredThreshold": csqIfDropConfigMinWredThreshold,
       "csqIfDropConfigMaxWredThreshold": csqIfDropConfigMaxWredThreshold,
       "csqIfDropConfigQueueBuffer": csqIfDropConfigQueueBuffer,
       "csqIfQueueTable": csqIfQueueTable,
       "csqIfQueueEntry": csqIfQueueEntry,
       "csqIfQueueDirection": csqIfQueueDirection,
       "csqIfQueueNumber": csqIfQueueNumber,
       "csqIfQueueWrrWeight": csqIfQueueWrrWeight,
       "csqIfQueueSizeWeight": csqIfQueueSizeWeight,
       "csqIfQueueStatsGranularity": csqIfQueueStatsGranularity,
       "csqIfQueueClassMapName": csqIfQueueClassMapName,
       "csqIfQueueScheduling": csqIfQueueScheduling,
       "csqIfQueueSrrWeight": csqIfQueueSrrWeight,
       "csqIfModeConfigTable": csqIfModeConfigTable,
       "csqIfModeConfigEntry": csqIfModeConfigEntry,
       "csqIfVlanBasedQosModeEnable": csqIfVlanBasedQosModeEnable,
       "csqIfConsistencyCheckTable": csqIfConsistencyCheckTable,
       "csqIfConsistencyCheckEntry": csqIfConsistencyCheckEntry,
       "csqIfConsistencyCheckEnable": csqIfConsistencyCheckEnable,
       "csqIfQosGroupInfoTable": csqIfQosGroupInfoTable,
       "csqIfQosGroupInfoEntry": csqIfQosGroupInfoEntry,
       "csqIfQosGroupInfoDirection": csqIfQosGroupInfoDirection,
       "csqIfQosGroupInfoGroupNumber": csqIfQosGroupInfoGroupNumber,
       "csqIfQosGroupInfoQueueSize": csqIfQosGroupInfoQueueSize,
       "csqIfQosGroupInfoHwMTU": csqIfQosGroupInfoHwMTU,
       "csqIfQosGroupInfoMTU": csqIfQosGroupInfoMTU,
       "csqIfQosGroupInfoDropType": csqIfQosGroupInfoDropType,
       "csqIfQosGroupInfoResumeThresh": csqIfQosGroupInfoResumeThresh,
       "csqIfQosGroupInfoPauseThresh": csqIfQosGroupInfoPauseThresh,
       "csqIfQosGroupInfoScheduling": csqIfQosGroupInfoScheduling,
       "csqIfQosGroupInfoBandwidth": csqIfQosGroupInfoBandwidth,
       "csqIfQosGroupInfoBandwidthUnits": csqIfQosGroupInfoBandwidthUnits,
       "csqIfQosGroupInfoShapeMinThresh": csqIfQosGroupInfoShapeMinThresh,
       "csqIfQosGroupInfoShapeMaxThresh": csqIfQosGroupInfoShapeMaxThresh,
       "csqIfQosGroupInfoShapeUnits": csqIfQosGroupInfoShapeUnits,
       "csqStatistics": csqStatistics,
       "csqIfStatsTable": csqIfStatsTable,
       "csqIfStatsEntry": csqIfStatsEntry,
       "csqIfStatsDirection": csqIfStatsDirection,
       "csqIfStatsQueueNumber": csqIfStatsQueueNumber,
       "csqIfStatsThresholdNumber": csqIfStatsThresholdNumber,
       "csqIfStatsDropPkts": csqIfStatsDropPkts,
       "csqModuleStatsTable": csqModuleStatsTable,
       "csqModuleStatsEntry": csqModuleStatsEntry,
       "csqModuleDropByPolicingPackets": csqModuleDropByPolicingPackets,
       "csqModuleTosChangedIpPackets": csqModuleTosChangedIpPackets,
       "csqModuleCosChangedIpPackets": csqModuleCosChangedIpPackets,
       "csqModuleCosChangedNonIpPackets": csqModuleCosChangedNonIpPackets,
       "csqModuleExpChangedMplsPackets": csqModuleExpChangedMplsPackets,
       "csqModuleStatsExtTable": csqModuleStatsExtTable,
       "csqModuleStatsExtEntry": csqModuleStatsExtEntry,
       "csqModuleTunnelEncapPackets": csqModuleTunnelEncapPackets,
       "csqModuleTunnelDecapPackets": csqModuleTunnelDecapPackets,
       "csqModuleDropByPolicingInOctets": csqModuleDropByPolicingInOctets,
       "csqModuleDropByPolicingOutOctets": csqModuleDropByPolicingOutOctets,
       "csqModuleFwdByPolicingInPackets": csqModuleFwdByPolicingInPackets,
       "csqModuleFwdByPolicingInOctets": csqModuleFwdByPolicingInOctets,
       "csqModuleFwdByPolicingOutPackets": csqModuleFwdByPolicingOutPackets,
       "csqModuleFwdByPolicingOutOctets": csqModuleFwdByPolicingOutOctets,
       "csqModuleHighExceedInPackets": csqModuleHighExceedInPackets,
       "csqModuleHighExceedInOctets": csqModuleHighExceedInOctets,
       "csqModuleHighExceedOutPackets": csqModuleHighExceedOutPackets,
       "csqModuleHighExceedOutOctets": csqModuleHighExceedOutOctets,
       "csqModuleLowExceedInPackets": csqModuleLowExceedInPackets,
       "csqModuleLowExceedInOctets": csqModuleLowExceedInOctets,
       "csqModuleLowExceedOutPackets": csqModuleLowExceedOutPackets,
       "csqModuleLowExceedOutOctets": csqModuleLowExceedOutOctets,
       "csqModuleDropByAggPolicerInPackets": csqModuleDropByAggPolicerInPackets,
       "csqModuleDropByAggPolicerInOctets": csqModuleDropByAggPolicerInOctets,
       "csqModuleDropByAggPolicerOutPackets": csqModuleDropByAggPolicerOutPackets,
       "csqModuleDropByAggPolicerOutOctets": csqModuleDropByAggPolicerOutOctets,
       "csqModuleFwdByAggPolicerInPackets": csqModuleFwdByAggPolicerInPackets,
       "csqModuleFwdByAggPolicerInOctets": csqModuleFwdByAggPolicerInOctets,
       "csqModuleFwdByAggPolicerOutPackets": csqModuleFwdByAggPolicerOutPackets,
       "csqModuleFwdByAggPolicerOutOctets": csqModuleFwdByAggPolicerOutOctets,
       "csqModuleAggHighExceedInPackets": csqModuleAggHighExceedInPackets,
       "csqModuleAggHighExceedInOctets": csqModuleAggHighExceedInOctets,
       "csqModuleAggHighExceedOutPackets": csqModuleAggHighExceedOutPackets,
       "csqModuleAggHighExceedOutOctets": csqModuleAggHighExceedOutOctets,
       "csqModuleAggLowExceedInPackets": csqModuleAggLowExceedInPackets,
       "csqModuleAggLowExceedInOctets": csqModuleAggLowExceedInOctets,
       "csqModuleAggLowExceedOutPackets": csqModuleAggLowExceedOutPackets,
       "csqModuleAggLowExceedOutOctets": csqModuleAggLowExceedOutOctets,
       "csqModuleDropByNetflowInPackets": csqModuleDropByNetflowInPackets,
       "csqModuleDropByNetflowInOctets": csqModuleDropByNetflowInOctets,
       "csqModuleDropByNetflowOutPackets": csqModuleDropByNetflowOutPackets,
       "csqModuleDropByNetflowOutOctets": csqModuleDropByNetflowOutOctets,
       "csqModuleFwdByNetflowInPackets": csqModuleFwdByNetflowInPackets,
       "csqModuleFwdByNetflowInOctets": csqModuleFwdByNetflowInOctets,
       "csqModuleFwdByNetflowOutPackets": csqModuleFwdByNetflowOutPackets,
       "csqModuleFwdByNetflowOutOctets": csqModuleFwdByNetflowOutOctets,
       "csqModuleNetflowExceedInPackets": csqModuleNetflowExceedInPackets,
       "csqModuleNetflowExceedInOctets": csqModuleNetflowExceedInOctets,
       "csqModuleNetflowExceedOutPackets": csqModuleNetflowExceedOutPackets,
       "csqModuleNetflowExceedOutOctets": csqModuleNetflowExceedOutOctets,
       "csqModuleCosChangedPackets": csqModuleCosChangedPackets,
       "csqModuleTrafficClassChangedPackets": csqModuleTrafficClassChangedPackets,
       "csqIfStatsExtTable": csqIfStatsExtTable,
       "csqIfStatsExtEntry": csqIfStatsExtEntry,
       "csqIfBpduDropPkts": csqIfBpduDropPkts,
       "csqIfQosGroupStatsTable": csqIfQosGroupStatsTable,
       "csqIfQosGroupStatsEntry": csqIfQosGroupStatsEntry,
       "csqIfQosGroupStatsDirection": csqIfQosGroupStatsDirection,
       "csqIfQosGroupStatsGroupNumber": csqIfQosGroupStatsGroupNumber,
       "csqIfQosGroupStatsType": csqIfQosGroupStatsType,
       "csqIfQosGroupStatsValue": csqIfQosGroupStatsValue,
       "csqIfPriGrpInBufUsageTable": csqIfPriGrpInBufUsageTable,
       "csqIfPriGrpInBufUsageEntry": csqIfPriGrpInBufUsageEntry,
       "csqIfPriGrpInBufUsageGrpNo": csqIfPriGrpInBufUsageGrpNo,
       "csqIfPriGrpInBufUsageMinCount": csqIfPriGrpInBufUsageMinCount,
       "csqIfPriGrpInBufUsageSharedCount": csqIfPriGrpInBufUsageSharedCount,
       "csqIfPriGrpInBufUsageHeadroomCount": csqIfPriGrpInBufUsageHeadroomCount,
       "csqIfPriGrpInBufUsageGlobalHeadroomCount": csqIfPriGrpInBufUsageGlobalHeadroomCount,
       "csqIfPriGrpInBufUsageSharedPeekCount": csqIfPriGrpInBufUsageSharedPeekCount,
       "csqIfPriGrpInBufUsageHeadroomPeekCount": csqIfPriGrpInBufUsageHeadroomPeekCount,
       "csqSharedPoolUsageTable": csqSharedPoolUsageTable,
       "csqSharedPoolUsageEntry": csqSharedPoolUsageEntry,
       "csqSharedPoolUsageInstNo": csqSharedPoolUsageInstNo,
       "csqSharedPoolUsagePoolNo": csqSharedPoolUsagePoolNo,
       "csqSharedPoolUsageUsed": csqSharedPoolUsageUsed,
       "csqSharedPoolUsageRemain": csqSharedPoolUsageRemain,
       "csqSharedPoolUsagePeak": csqSharedPoolUsagePeak,
       "csqSharedPoolUsageTotal": csqSharedPoolUsageTotal,
       "csqSharedPoolUsageUsedTx": csqSharedPoolUsageUsedTx,
       "csqSharedPoolUsageRemainTx": csqSharedPoolUsageRemainTx,
       "csqSharedPoolUsagePeakTx": csqSharedPoolUsagePeakTx,
       "csqSharedPoolUsageTotalTx": csqSharedPoolUsageTotalTx,
       "csqSharedPoolUsageNameTx": csqSharedPoolUsageNameTx,
       "csqHwSharedPoolUsageTable": csqHwSharedPoolUsageTable,
       "csqHwSharedPoolUsageEntry": csqHwSharedPoolUsageEntry,
       "csqHwSharedPoolDeviceId": csqHwSharedPoolDeviceId,
       "csqHwSharedPoolUsageInstNo": csqHwSharedPoolUsageInstNo,
       "csqHwSharedPoolStatsDirection": csqHwSharedPoolStatsDirection,
       "csqHwSharedPoolStatsType": csqHwSharedPoolStatsType,
       "csqHwSharedPoolUsageUsed": csqHwSharedPoolUsageUsed,
       "csqHwSharedPoolUsageRemain": csqHwSharedPoolUsageRemain,
       "csqHwSharedPoolUsageShared": csqHwSharedPoolUsageShared,
       "csqHwSharedPoolUsageTotal": csqHwSharedPoolUsageTotal,
       "csqPolicerUsage": csqPolicerUsage,
       "csqPolicerUsageTable": csqPolicerUsageTable,
       "csqPolicerUsageEntry": csqPolicerUsageEntry,
       "csqPolicerType": csqPolicerType,
       "csqPolicerUsed": csqPolicerUsed,
       "csqPolicerTotal": csqPolicerTotal,
       "csqModule": csqModule,
       "csqModuleDscpRewriteEnableTable": csqModuleDscpRewriteEnableTable,
       "csqModuleDscpRewriteEnableEntry": csqModuleDscpRewriteEnableEntry,
       "csqModuleDscpRewriteEnable": csqModuleDscpRewriteEnable,
       "ciscoSwitchQosMIBConformance": ciscoSwitchQosMIBConformance,
       "ciscoSwitchQosMIBCompliances": ciscoSwitchQosMIBCompliances,
       "ciscoSwitchQosMIBCompliance": ciscoSwitchQosMIBCompliance,
       "ciscoSwitchQosMIBComplianceRev2": ciscoSwitchQosMIBComplianceRev2,
       "ciscoSwitchQosMIBComplianceRev3": ciscoSwitchQosMIBComplianceRev3,
       "ciscoSwitchQosMIBComplianceRev4": ciscoSwitchQosMIBComplianceRev4,
       "ciscoSwitchQosMIBComplianceRev5": ciscoSwitchQosMIBComplianceRev5,
       "ciscoSwitchQosMIBComplianceRev6": ciscoSwitchQosMIBComplianceRev6,
       "ciscoSwitchQosMIBComplianceRev7": ciscoSwitchQosMIBComplianceRev7,
       "ciscoSwitchQosMIBComplianceRev8": ciscoSwitchQosMIBComplianceRev8,
       "ciscoSwitchQosMIBGroups": ciscoSwitchQosMIBGroups,
       "ciscoSwitchQosMappingGroup": ciscoSwitchQosMappingGroup,
       "ciscoSwitchQosMutationGroup": ciscoSwitchQosMutationGroup,
       "ciscoSwitchQosIfConfigGroup": ciscoSwitchQosIfConfigGroup,
       "ciscoSwitchQosIfCosToQueueGroup": ciscoSwitchQosIfCosToQueueGroup,
       "ciscoSwitchQosIfDropConfigGroup": ciscoSwitchQosIfDropConfigGroup,
       "ciscoSwitchQosIfQueueGroup": ciscoSwitchQosIfQueueGroup,
       "ciscoSwitchQosIfStatsGroup": ciscoSwitchQosIfStatsGroup,
       "ciscoSwitchQosModuleStatsGroup": ciscoSwitchQosModuleStatsGroup,
       "ciscoSwitchQosIfDscpAssignGroup": ciscoSwitchQosIfDscpAssignGroup,
       "ciscoSwitchQosDscpRewriteGroup": ciscoSwitchQosDscpRewriteGroup,
       "ciscoSwitchQosRedirectPolicingGroup": ciscoSwitchQosRedirectPolicingGroup,
       "ciscoSwitchQosPortQueueingGroup": ciscoSwitchQosPortQueueingGroup,
       "ciscoSwitchQosMarkingStatsGroup": ciscoSwitchQosMarkingStatsGroup,
       "ciscoSwitchQosIfCCGroup": ciscoSwitchQosIfCCGroup,
       "ciscoSwitchQosIfModeConfigGroup": ciscoSwitchQosIfModeConfigGroup,
       "ciscoSwitchQosPolicerUsageGroup": ciscoSwitchQosPolicerUsageGroup,
       "ciscoSwitchQosModuleStatsExtGroup": ciscoSwitchQosModuleStatsExtGroup,
       "ciscoSwitchQosIfStatsExtGroup": ciscoSwitchQosIfStatsExtGroup,
       "ciscoSwitchQosModuleDscpRewriteGroup": ciscoSwitchQosModuleDscpRewriteGroup,
       "ciscoSwitchQosModuleClassChangedGroup": ciscoSwitchQosModuleClassChangedGroup,
       "ciscoSwitchQosTenGOnlyModeGroup": ciscoSwitchQosTenGOnlyModeGroup,
       "ciscoSwitchQosIfQueueModeGroup": ciscoSwitchQosIfQueueModeGroup,
       "ciscoSwitchQosIfLanQueuingGroup": ciscoSwitchQosIfLanQueuingGroup,
       "ciscoSwitchQosIfQueueBufferGroup": ciscoSwitchQosIfQueueBufferGroup,
       "ciscoSwitchQosIfQueueSchedulingGroup": ciscoSwitchQosIfQueueSchedulingGroup,
       "ciscoSwitchQosIfQueueingGroup": ciscoSwitchQosIfQueueingGroup,
       "ciscoSwitchQosIfQosGroupInfoGroup": ciscoSwitchQosIfQosGroupInfoGroup,
       "ciscoSwitchQosIfQosGroupStatsGroup": ciscoSwitchQosIfQosGroupStatsGroup,
       "ciscoSwitchQosIfPriGrpInBufUsageGroup": ciscoSwitchQosIfPriGrpInBufUsageGroup,
       "ciscoSwitchQosServicePoolUsageGroup": ciscoSwitchQosServicePoolUsageGroup,
       "ciscoSwitchQosServicePoolCellSizeGroup": ciscoSwitchQosServicePoolCellSizeGroup,
       "ciscoSwitchQosIfQosGroupInfoShapeGroup": ciscoSwitchQosIfQosGroupInfoShapeGroup,
       "ciscoSwitchQosHwServicePoolUsageGroup": ciscoSwitchQosHwServicePoolUsageGroup,
       "ciscoSwitchQosServicePoolUsageTxGroup": ciscoSwitchQosServicePoolUsageTxGroup}
)
