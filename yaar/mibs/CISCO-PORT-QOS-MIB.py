# SNMP MIB module (CISCO-PORT-QOS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-PORT-QOS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:57:02 2026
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

(Dscp,
 QosLayer2Cos) = mibBuilder.importSymbols(
    "CISCO-QOS-PIB-MIB",
    "Dscp",
    "QosLayer2Cos")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(vtpVlanIndex,) = mibBuilder.importSymbols(
    "CISCO-VTP-MIB",
    "vtpVlanIndex")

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

ciscoPortQosMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 189)
)
if mibBuilder.loadTexts:
    ciscoPortQosMIB.setRevisions(
        ("2015-09-25 00:00",
         "2008-09-10 00:00",
         "2008-03-05 00:00",
         "2008-01-09 00:00",
         "2006-02-17 00:00",
         "2005-02-23 00:00",
         "2004-05-20 00:00",
         "2004-01-30 00:00",
         "2002-03-20 00:00",
         "2001-05-15 00:00",
         "2000-12-20 00:00")
    )
if mibBuilder.loadTexts:
    ciscoPortQosMIB.setLastUpdated("201509250000Z")
if mibBuilder.loadTexts:
    ciscoPortQosMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoPortQosMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134-1706 USA Tel: +1 800 553-NETS E-mail: cs-port-qos@cisco.com")
if mibBuilder.loadTexts:
    ciscoPortQosMIB.setDescription("Cisco PORT QOS MIB - Overview This MIB module is for the management of Cisco's per port rate-limiting and traffic shaping on L3 switch/Router Platform(s). Per-port rate-limiting is a traffic control method. A set of rate limits are applied to the traffic traversing an interface. Each rate limit has a configurable action that is taken when rate limiting criteria is met. Per-port traffic shaping is a traffic control method. The user can restrict the amount of traffic coming out of a physical port. Excess traffic is buffered within the router/switch to the extent possible. A class represents a class of traffic. It is defined via the specification of the packet matching criteria that identifies packets that are to belong to the class. Class-default: In addition to user defined classes, a pre-existing class named 'class-default' exists to represent all packets that do not match any of the user defined classes. This class-default exists so that policies can be defined for this group of packets that do not match any user defined classes. Actions are individual policies (e.g.: policing) that can be applied to a traffic class. A policy represents a set of actions that are to be applied to a set of traffic classes. The policy is associated with a target (like a port) and the direction of traffic on that target to which the policy is to be applied. A hierarchical policy is one in which an entire policy is directly assigned to a class of traffic. Thus, a hierarchical policy is a nested policy that contains a set of the pair of a child-policy and the traffic-class to which it is applied. DSCP (Differentiated Services Code Point) is the six most significant bits of the ToS field in a IP packet header. CoS (Class of Service) is the three bits in the layer 2 header that indicates user priority value assigned to this packet. This MIB module also provides per port QoS statistics.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoPortQosMIBObjects_ObjectIdentity = ObjectIdentity
ciscoPortQosMIBObjects = _CiscoPortQosMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1)
)
_CportQosRLConfig_ObjectIdentity = ObjectIdentity
cportQosRLConfig = _CportQosRLConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 1)
)
_CportQosRLConfigTable_Object = MibTable
cportQosRLConfigTable = _CportQosRLConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cportQosRLConfigTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosRLConfigTable.setDescription("A table of rate limit configuration entries. Rate Limiting is a method of traffic control. It allows a set of rate limits to be configured and applied to packets flowing into/out of an interface to regulate network traffic. This object is deprecated and replaced by cbQosPoliceCfgTable in CISCO-CLASS-BASED-QOS-MIB. Rate limit is functionally same as police action in current QoS implementation on various platforms.")
_CportQosRLConfigEntry_Object = MibTableRow
cportQosRLConfigEntry = _CportQosRLConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 1, 1, 1)
)
cportQosRLConfigEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-PORT-QOS-MIB", "cportQosRLConfigDirection"),
)
if mibBuilder.loadTexts:
    cportQosRLConfigEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosRLConfigEntry.setDescription("A collection of rate-limit configuration objects for a particular interface. Entries in the cportQosRLConfigTable are created and deleted by non-SNMP methods. Creation of these entries is dependent upon configuration of a physical interface. Further, the physical interfaces which are configured for port-qos, can only have these entries. The ifIndex in the INDEX clause identifies the interface number for a physical interface. This object is deprecated and replaced by cbQosPoliceCfgEntry in CISCO-CLASS-BASED-QOS-MIB.")


class _CportQosRLConfigDirection_Type(Integer32):
    """Custom type cportQosRLConfigDirection based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("input", 1),
          ("output", 2))
    )


_CportQosRLConfigDirection_Type.__name__ = "Integer32"
_CportQosRLConfigDirection_Object = MibTableColumn
cportQosRLConfigDirection = _CportQosRLConfigDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 1, 1, 1, 1),
    _CportQosRLConfigDirection_Type()
)
cportQosRLConfigDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cportQosRLConfigDirection.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosRLConfigDirection.setDescription("The direction in which the rate-limit is applied to packet: input statistics of the input packets. output statistics of the output packets. This object is deprecated and replaced by cbQosPolicyDirection in CISCO-CLASS-BASED-QOS-MIB. This object is deprecated for the same reason mentioned in description of cportQosRLConfigTable.")
_CportQosRLConfigEnable_Type = TruthValue
_CportQosRLConfigEnable_Object = MibTableColumn
cportQosRLConfigEnable = _CportQosRLConfigEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 1, 1, 1, 2),
    _CportQosRLConfigEnable_Type()
)
cportQosRLConfigEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cportQosRLConfigEnable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosRLConfigEnable.setDescription("This indicates the rate-limit is enabled or disabled. A value of true(1) indicates the rate-limit is enabled and a value of false(2) indicates it's disabled. Writing a value of true(1) to this object also requires writing a valid value to the cportQosRLConfigRate at the same time. Writing to cportQosRLConfigBurstSize is optional. This object is deprecated, but there is no direct mapping to any object. To obtain information about police being configured or not on a given interface, cbQosPoliceCfgEntry can be queried. To query, cbQosPoliceCfgEntry following steps can be followed: Step 1: Use ifIndex and cbQosPolicyDirection to index into cbQosInterfacePolicyTable to obtain cbQosIFPolicyIndex, which same as cbQosPolicyIndex. Step 2: Walk through all entries for given cbQosPolicyIndex in cbQosObjectsTable. If there is entry with cbQosObjectsType as 'police', then the corresponding cbQosConfigIndex corresponds to the index for cbQosPoliceCfgEntry. If such entry exists, then policer is enabled (i.e. true) on that ifIndex in cbQosPolicyDirection, else it is not (i.e. false).")


class _CportQosRLConfigRate_Type(Integer32):
    """Custom type cportQosRLConfigRate based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(32000, 2147483647),
    )


_CportQosRLConfigRate_Type.__name__ = "Integer32"
_CportQosRLConfigRate_Object = MibTableColumn
cportQosRLConfigRate = _CportQosRLConfigRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 1, 1, 1, 3),
    _CportQosRLConfigRate_Type()
)
cportQosRLConfigRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cportQosRLConfigRate.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosRLConfigRate.setUnits("bits per second")
if mibBuilder.loadTexts:
    cportQosRLConfigRate.setDescription("This is the sustained rate permitted by the rate limit. Writing to this object also requires writing a value of true(1) to cportQosRLConfigEnable at the same time. This object is deprecated and replaced by cbQosPoliceCfgRate in CISCO-CLASS-BASED-QOS-MIB. cbQosPoliceCfgRate is in cbQosPoliceCfgEntry, which can be queried using ifIndex and cbQosPolicyDirection in the same fashion as mentioned in cportQosRLConfigEnable.")


class _CportQosRLConfigBurstSize_Type(Integer32):
    """Custom type cportQosRLConfigBurstSize based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 64000),
    )


_CportQosRLConfigBurstSize_Type.__name__ = "Integer32"
_CportQosRLConfigBurstSize_Object = MibTableColumn
cportQosRLConfigBurstSize = _CportQosRLConfigBurstSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 1, 1, 1, 4),
    _CportQosRLConfigBurstSize_Type()
)
cportQosRLConfigBurstSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cportQosRLConfigBurstSize.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosRLConfigBurstSize.setUnits("bytes")
if mibBuilder.loadTexts:
    cportQosRLConfigBurstSize.setDescription("The burst size. The amount of traffic, in bytes, in excess of the sustained rate which will be instantaneously permitted by the rate limit. Writing to this object also requires writing a value of true(1) to cportQosRLConfigEnable and a valid value to the cportQosRLConfigRate at the same time. This object is deprecated and replaced by cbQosPoliceCfgBurstSize in CISCO-CLASS-BASED-QOS-MIB. cbQosPoliceCfgBurstSize is in cbQosPoliceCfgEntry, which can be queried using ifIndex and cbQosPolicyDirection in the same fashion as mentioned in cportQosRLConfigEnable.")
_CportQosTSConfig_ObjectIdentity = ObjectIdentity
cportQosTSConfig = _CportQosTSConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 2)
)
_CportQosTSConfigTable_Object = MibTable
cportQosTSConfigTable = _CportQosTSConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cportQosTSConfigTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosTSConfigTable.setDescription("A table of traffic-shaping action configuration entries. This object is deprecated and replaced by cbQosTSCfgTable in CISCO-CLASS-BASED-QOS-MIB.")
_CportQosTSConfigEntry_Object = MibTableRow
cportQosTSConfigEntry = _CportQosTSConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 2, 1, 1)
)
cportQosTSConfigEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cportQosTSConfigEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosTSConfigEntry.setDescription("A collection of traffic shaping action configuration objects for a particular interface. Entries in the cportQosTSConfigTable are created and deleted by non-SNMP methods. Creation of these entries is dependent upon configuration of a physical interface. Further, the physical interfaces which are configured for port-qos, can only have these entries. The ifIndex in the INDEX clause identifies the interface number for a physical interface. This object is deprecated and replaced by cbQosTSCfgEntry in CISCO-CLASS-BASED-QOS-MIB.")
_CportQosTSConfigEnable_Type = TruthValue
_CportQosTSConfigEnable_Object = MibTableColumn
cportQosTSConfigEnable = _CportQosTSConfigEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 2, 1, 1, 1),
    _CportQosTSConfigEnable_Type()
)
cportQosTSConfigEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cportQosTSConfigEnable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosTSConfigEnable.setDescription("This indicates the traffic shaping is enabled or disabled. A value of true(1) indicates the traffic shaping is enabled and a value of false(2) indicates it's disabled. Writing a value of true(1) to this object also requires writing a valid value to the cportQosTSConfigRate at the same time. Writing to cportQosTSConfigBurstSize is optional. This object is deprecated and there is no direct replacement. To obtain information about police being configured or not on a given interface, cbQosTSCfgEntry can be queried. To query cbQosTSCfgEntry for a given interface, following steps can be followed: Step 1: Use ifIndex and cbQosPolicyDirection index into to cbQosInterfacePolicyTable and obtain cbQosIFPolicyIndex which same as cbQosPolicyIndex. Step 2: Use cbQosPolicyIndex to index into cbQosObjectsTable and get all entries for this policy index. Among these entries search for entry with cbQosObjectsType as 'trafficShaping'. If such entry exists, then TS is enabled (i.e. true) , else it is not(i.e. false). This query can be run for both values of cbQosPolicyDirection, 'input' and 'output' to obtain information for a given ifIndex.")


class _CportQosTSConfigRate_Type(Integer32):
    """Custom type cportQosTSConfigRate based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(32000, 2147483647),
    )


_CportQosTSConfigRate_Type.__name__ = "Integer32"
_CportQosTSConfigRate_Object = MibTableColumn
cportQosTSConfigRate = _CportQosTSConfigRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 2, 1, 1, 2),
    _CportQosTSConfigRate_Type()
)
cportQosTSConfigRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cportQosTSConfigRate.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosTSConfigRate.setUnits("bits per second")
if mibBuilder.loadTexts:
    cportQosTSConfigRate.setDescription("This is the sustained rate permitted by the traffic shaping. Writing to this object also requires writing a value of true(1) to cportQosTSConfigEnable at the same time. This object is deprecated and replaced by cbQosTSCfgRate in CISCO-CLASS-BASED-QOS-MIB. cbQosTSCfgRate is in CbQosTSCfgEntry, which can be queried by using ifIndex and cbQosPolicyDirection in same fashion as mentioned in cportQosTSConfigEnable.")


class _CportQosTSConfigBurstSize_Type(Integer32):
    """Custom type cportQosTSConfigBurstSize based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 512000),
    )


_CportQosTSConfigBurstSize_Type.__name__ = "Integer32"
_CportQosTSConfigBurstSize_Object = MibTableColumn
cportQosTSConfigBurstSize = _CportQosTSConfigBurstSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 2, 1, 1, 3),
    _CportQosTSConfigBurstSize_Type()
)
cportQosTSConfigBurstSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cportQosTSConfigBurstSize.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosTSConfigBurstSize.setUnits("bits")
if mibBuilder.loadTexts:
    cportQosTSConfigBurstSize.setDescription("The amount of traffic, in bits, in excess of the sustained traffic shaping rate that will be instantaneously permitted by this feature. Writing to this object also requires writing a value of true(1) to cportQosTSConfigEnable and a valid value to the cportQosTSConfigRate at the same time. This object is deprecated and replaced by cbQosTSCfgBurstSize in CISCO-CLASS-BASED-QOS-MIB. cbQosTSCfgBurstSize is in CbQosTSCfgEntry, which can be queried using ifIndex and cbQosPolicyDirection in same fashion as mentioned in cportQosTSConfigEnable.")
_CportQosStatistics_ObjectIdentity = ObjectIdentity
cportQosStatistics = _CportQosStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3)
)


class _CportQosIndexType_Type(Integer32):
    """Custom type cportQosIndexType based on Integer32"""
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
          ("dscp", 2),
          ("ipPrecedence", 3),
          ("cos", 4))
    )


_CportQosIndexType_Type.__name__ = "Integer32"
_CportQosIndexType_Object = MibScalar
cportQosIndexType = _CportQosIndexType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 1),
    _CportQosIndexType_Type()
)
cportQosIndexType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosIndexType.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosIndexType.setDescription("This object specifies the sorting mechanism used to collect and store the statistical QoS information. This object value is device dependent and it could be optionally configured via command-line. This object has been deprecated in order to make the selection of sorting mechanism selectable from the MIB. The replacement object is cportQosIndexTypeNew.")
_CportQosStatsTable_Object = MibTable
cportQosStatsTable = _CportQosStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cportQosStatsTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosStatsTable.setDescription("This table specifies QoS port related Statistical information. This object is deprecated and replaced by various action specific table in CISCO-CLASS-BASED-QOS-MIB. To view port specific policy execution stats on interface, policy on that interface can be looked up and then action specific can be obtained from that policy info. Following steps illustrates this. Step 1: Use ifIndex and cbQosPolicyDirection to lookup cbQosInterfacePolicyEntry and obtain cbQosIFPolicyIndex which is same as cbQosPolicyIndex. Step 2: Index cbQosPolicyIndex into cbQosObjectsTable and obtain all entries corresponding to this policy instance of cbQosPolicyIndex. Step 3: With the obtained entries, filter the ones with desired action in cbQosObjectsType. For example, to get all policing action stats, filter on cbQosObjectsType = 'police'. Step 4: Collect all cbQosObjectsIndex for all such filtered entries. Step 5: Index cbQosPolicyIndex and cbQosObjectsIndex into corresponding action specific stats table to obtain corresponding stats. For example, for policer action, cbQosPoliceStatsEntry can be indexed. ")
_CportQosStatsEntry_Object = MibTableRow
cportQosStatsEntry = _CportQosStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 2, 1)
)
cportQosStatsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-PORT-QOS-MIB", "cportQosDirection"),
    (0, "CISCO-PORT-QOS-MIB", "cportQosIndex"),
)
if mibBuilder.loadTexts:
    cportQosStatsEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosStatsEntry.setDescription("Each entry in this table describes the QoS port statistical information which are : pre/post policy pkts/octets counts, drop pkts/octets, classified pkts/octets. This object is deprecated and replaced by various action specific stats in CISCO-CLASS-BASED-QOS-MIB as described in cportQosStatsTable.")


class _CportQosDirection_Type(Integer32):
    """Custom type cportQosDirection based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("ingress", 1),
          ("egress", 2))
    )


_CportQosDirection_Type.__name__ = "Integer32"
_CportQosDirection_Object = MibTableColumn
cportQosDirection = _CportQosDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 2, 1, 1),
    _CportQosDirection_Type()
)
cportQosDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cportQosDirection.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosDirection.setDescription("The direction of the reported statistics: -'ingress' statistics for the input direction. -'egress' statistics for the output direction. This object is deprecated and replaced by cbQosPolicyDirection in CISCO-CLASS-BASED-QOS-MIB.")
_CportQosIndex_Type = Unsigned32
_CportQosIndex_Object = MibTableColumn
cportQosIndex = _CportQosIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 2, 1, 2),
    _CportQosIndex_Type()
)
cportQosIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cportQosIndex.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosIndex.setDescription("An arbitrary integer to identify this entry. cportQosIndex value, which may have non-contiguous range, is linked to cportQosIndexType: -if cportQosIndexTypeNew equals 'none', cportQosIndex is constant with the value of 1 and all statistics are classified per port -if cportQosIndexTypeNew equals 'DSCP', cportQosIndex range is from 1 to 65 and all statistics are classified per port and DSCP value. The range of DSCP values reported is shifted up one meaning a cportQosIndex of 1 translates to a packet DSCP value of 0. Value of 65 is an arbitrary number used to report aggregate counts of packets which were not displayed in the 1 to 64 range. This usually happens when the range value of cportQosIndex is non-contiguous -if cportQosIndexTypeNew equals 'ipPrecedence', cportQosIndex range is from 1 to 8 and all statistics are classified per port and IP precedence value. The range of IP precedence values reported is shifted up one meaning a cportQosIndex of 1 translates to an IP precedence value of 0 -if cportQosIndexTypeNew equals 'cos', cportQosIndex range is from 1 to 8 and all statistics are classified per interface and L2 COS value. The range of COS values reported is shifted up one meaning a cportQosIndex of 1 translates to a COS value of 0 -if cportQosIndexTypeNew equals 'police', cportQosIndex range is from 1 to 65 and all statistics are classified per interface and police index. The police indexes are arbitrary numbers that do not correlate to policers names or identifiers. This object is deprecated and has no direct replacement. As indicated in description of cportQosStatsEntry, since stats table in CISCO-CLASS-BASED-QOS-MIB are action specific, this object is not required to classify the stats per action.")
_CportQosPrePolicyPkts_Type = Counter64
_CportQosPrePolicyPkts_Object = MibTableColumn
cportQosPrePolicyPkts = _CportQosPrePolicyPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 2, 1, 3),
    _CportQosPrePolicyPkts_Type()
)
cportQosPrePolicyPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosPrePolicyPkts.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosPrePolicyPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cportQosPrePolicyPkts.setDescription("The count of packets prior to executing any QoS policies. This object is deprecated and replaced by corresponding action specific pre policy counter in CISCO-CLASS-BASED-QOS-MIB. Since CISCO-CLASS-BASED-QOS-MIB has action based stats, there is no direct mapping for this object.")
_CportQosPrePolicyOctets_Type = Counter64
_CportQosPrePolicyOctets_Object = MibTableColumn
cportQosPrePolicyOctets = _CportQosPrePolicyOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 2, 1, 4),
    _CportQosPrePolicyOctets_Type()
)
cportQosPrePolicyOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosPrePolicyOctets.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosPrePolicyOctets.setUnits("octets")
if mibBuilder.loadTexts:
    cportQosPrePolicyOctets.setDescription("The count of octets prior to executing any QoS policies. This object is deprecated and replaced by corresponding action specific pre policy counter in CISCO-CLASS-BASED-QOS-MIB. Since CISCO-CLASS-BASED-QOS-MIB has action based stats, there is no direct mapping for this object.")
_CportQosPostPolicyPkts_Type = Counter64
_CportQosPostPolicyPkts_Object = MibTableColumn
cportQosPostPolicyPkts = _CportQosPostPolicyPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 2, 1, 5),
    _CportQosPostPolicyPkts_Type()
)
cportQosPostPolicyPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosPostPolicyPkts.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosPostPolicyPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cportQosPostPolicyPkts.setDescription("The count of packets after executing QoS policies. This object is deprecated and replaced by corresponding action specific pre policy counter in CISCO-CLASS-BASED-QOS-MIB. Since CISCO-CLASS-BASED-QOS-MIB has action based stats, there is no direct mapping for this object.")
_CportQosPostPolicyOctets_Type = Counter64
_CportQosPostPolicyOctets_Object = MibTableColumn
cportQosPostPolicyOctets = _CportQosPostPolicyOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 2, 1, 6),
    _CportQosPostPolicyOctets_Type()
)
cportQosPostPolicyOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosPostPolicyOctets.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosPostPolicyOctets.setUnits("octets")
if mibBuilder.loadTexts:
    cportQosPostPolicyOctets.setDescription("The count of octets after executing QoS policies. This object is deprecated and replaced by corresponding action specific pre policy counter in CISCO-CLASS-BASED-QOS-MIB. Since CISCO-CLASS-BASED-QOS-MIB has action based stats, there is no direct mapping for this object.")
_CportQosDropPkts_Type = Counter64
_CportQosDropPkts_Object = MibTableColumn
cportQosDropPkts = _CportQosDropPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 2, 1, 7),
    _CportQosDropPkts_Type()
)
cportQosDropPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosDropPkts.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosDropPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cportQosDropPkts.setDescription("The count of dropped packets as the result of queuing and scheduling related QoS features that can produce drops. This object is deprecated and replaced by corresponding action specific pre policy counter in CISCO-CLASS-BASED-QOS-MIB. Since CISCO-CLASS-BASED-QOS-MIB has action based stats, there is no direct mapping for this object.")
_CportQosDropOctets_Type = Counter64
_CportQosDropOctets_Object = MibTableColumn
cportQosDropOctets = _CportQosDropOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 2, 1, 8),
    _CportQosDropOctets_Type()
)
cportQosDropOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosDropOctets.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosDropOctets.setUnits("octets")
if mibBuilder.loadTexts:
    cportQosDropOctets.setDescription("The count of dropped octets as the result of queuing and scheduling related QoS features that can produce drops. This object is deprecated and replaced by corresponding action specific pre policy counter in CISCO-CLASS-BASED-QOS-MIB. Since CISCO-CLASS-BASED-QOS-MIB has action based stats, there is no direct mapping for this object.")
_CportQosClassifiedOctets_Type = Counter64
_CportQosClassifiedOctets_Object = MibTableColumn
cportQosClassifiedOctets = _CportQosClassifiedOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 2, 1, 9),
    _CportQosClassifiedOctets_Type()
)
cportQosClassifiedOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosClassifiedOctets.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosClassifiedOctets.setUnits("octets")
if mibBuilder.loadTexts:
    cportQosClassifiedOctets.setDescription("The count of classified octets during QoS. This object is deprecated and replaced by various stats table objects in CISCO-CLASS-BASED-QOS-MIB. cbQosCMPrePolicyByte64 in CbQosCMStatsEntry be used in place this object. Entry specific to a given ifIndex and cbQosPolicyDirection can be obtained in same fashion as described in description of cportQosStatsTable, with exception of step 5. In step 5, index cbQosPolicyIndex and cbQosObjectsIndex into CbQosCMStatsEntry to obtain cbQosCMPrePolicyByte64 in that entry. ")
_CportQosClassifiedPkts_Type = Counter64
_CportQosClassifiedPkts_Object = MibTableColumn
cportQosClassifiedPkts = _CportQosClassifiedPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 2, 1, 10),
    _CportQosClassifiedPkts_Type()
)
cportQosClassifiedPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosClassifiedPkts.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosClassifiedPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cportQosClassifiedPkts.setDescription("The count of classified packets during QoS. This object is deprecated and replaced by various stats table objects in CISCO-CLASS-BASED-QOS-MIB. cbQosCMPrePolicyPkt64 in CbQosCMStatsEntry be used in place this object. Entry specific to a given ifIndex and cbQosPolicyDirection can be obtained in same fashion as described in description of cportQosStatsTable, with exception of step 5. In step 5, index cbQosPolicyIndex and cbQosObjectsIndex into CbQosCMStatsEntry to obtain cbQosCMPrePolicyPkt64 in that entry.")
_CportQosNoChangePkts_Type = Counter64
_CportQosNoChangePkts_Object = MibTableColumn
cportQosNoChangePkts = _CportQosNoChangePkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 2, 1, 11),
    _CportQosNoChangePkts_Type()
)
cportQosNoChangePkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosNoChangePkts.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosNoChangePkts.setUnits("packets")
if mibBuilder.loadTexts:
    cportQosNoChangePkts.setDescription("The count of packets maintain unchange after executing QoS policies. This object is deprecated and replaced by various stats table object in CISCO-CLASS-BASED-QOS-MIB. There is no direct mapping of this object as it depends on action for which stats being asked for. For example, to obtain No change packet for policer action, cbQosPoliceConformedPkt64 from CbQosPoliceStatsEntry can be used. Steps to index into CbQosPoliceStatsEntry using ifIndex and cbQosPolicyDirection is described in the description of cportQosStatsTable.")
_CportQosNoChangeOctets_Type = Counter64
_CportQosNoChangeOctets_Object = MibTableColumn
cportQosNoChangeOctets = _CportQosNoChangeOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 2, 1, 12),
    _CportQosNoChangeOctets_Type()
)
cportQosNoChangeOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosNoChangeOctets.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosNoChangeOctets.setUnits("octets")
if mibBuilder.loadTexts:
    cportQosNoChangeOctets.setDescription("The count of octets maintain unchange after executing QoS policies. This object is deprecated and replaced by various stats table object in CISCO-CLASS-BASED-QOS-MIB. There is no direct mapping of this object as it depends on action for which stats being asked for. For example, to obtain No change packet for policer action, cbQosPoliceConformedPkt64 from CbQosPoliceStatsEntry can be used. Steps to index into CbQosPoliceStatsEntry using ifIndex and cbQosPolicyDirection is described in the description of cportQosStatsTable.")
_CportQosInProfPolicyPkts_Type = Counter64
_CportQosInProfPolicyPkts_Object = MibTableColumn
cportQosInProfPolicyPkts = _CportQosInProfPolicyPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 2, 1, 13),
    _CportQosInProfPolicyPkts_Type()
)
cportQosInProfPolicyPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosInProfPolicyPkts.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosInProfPolicyPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cportQosInProfPolicyPkts.setDescription("The count of packets that are within the policer profile limit configured for this policy. This object is deprecated and replaced by cbQosPoliceConformedPkt64 in CISCO-CLASS-BASED-QOS-MIB.")
_CportQosOutOfProfPolicyPkts_Type = Counter64
_CportQosOutOfProfPolicyPkts_Object = MibTableColumn
cportQosOutOfProfPolicyPkts = _CportQosOutOfProfPolicyPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 2, 1, 14),
    _CportQosOutOfProfPolicyPkts_Type()
)
cportQosOutOfProfPolicyPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosOutOfProfPolicyPkts.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosOutOfProfPolicyPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cportQosOutOfProfPolicyPkts.setDescription("The count of packets that exceed the policer profile limit configured for this policy. This object is deprecated and replaced by cbQosPoliceExceededPkt64 in CISCO-CLASS-BASED-QOS-MIB.")
_CportQosInProfPolicyOctets_Type = Counter64
_CportQosInProfPolicyOctets_Object = MibTableColumn
cportQosInProfPolicyOctets = _CportQosInProfPolicyOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 2, 1, 15),
    _CportQosInProfPolicyOctets_Type()
)
cportQosInProfPolicyOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosInProfPolicyOctets.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosInProfPolicyOctets.setUnits("octets")
if mibBuilder.loadTexts:
    cportQosInProfPolicyOctets.setDescription("The count of octets that are within the policer profile limit configured for this policy. This object is deprecated and replaced by cbQosPoliceConformedByte64 in CISCO-CLASS-BASED-QOS-MIB.")
_CportQosOutOfProfPolicyOctets_Type = Counter64
_CportQosOutOfProfPolicyOctets_Object = MibTableColumn
cportQosOutOfProfPolicyOctets = _CportQosOutOfProfPolicyOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 2, 1, 16),
    _CportQosOutOfProfPolicyOctets_Type()
)
cportQosOutOfProfPolicyOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosOutOfProfPolicyOctets.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosOutOfProfPolicyOctets.setUnits("octets")
if mibBuilder.loadTexts:
    cportQosOutOfProfPolicyOctets.setDescription("The count of octets that exceed the policer profile limit configured for this policy. This objected is deprecated and replaced by cbQosPoliceExceededByte64 in CISCO-CLASS-BASED-QOS-MIB.")
_CportQosViolateProfPolicyPkts_Type = Counter64
_CportQosViolateProfPolicyPkts_Object = MibTableColumn
cportQosViolateProfPolicyPkts = _CportQosViolateProfPolicyPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 2, 1, 17),
    _CportQosViolateProfPolicyPkts_Type()
)
cportQosViolateProfPolicyPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosViolateProfPolicyPkts.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosViolateProfPolicyPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cportQosViolateProfPolicyPkts.setDescription("The count of packets that violate the policer profile limit configured for this policy. This object is deprecated and replaced by cbQosPoliceViolatedPkt64 in CISCO-CLASS-BASED-QOS-MIB.")
_CportQosViolateProfPolicyOctets_Type = Counter64
_CportQosViolateProfPolicyOctets_Object = MibTableColumn
cportQosViolateProfPolicyOctets = _CportQosViolateProfPolicyOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 2, 1, 18),
    _CportQosViolateProfPolicyOctets_Type()
)
cportQosViolateProfPolicyOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosViolateProfPolicyOctets.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosViolateProfPolicyOctets.setUnits("octets")
if mibBuilder.loadTexts:
    cportQosViolateProfPolicyOctets.setDescription("The count of octets that violate the policer profile limit configured for this policy. This object is deprecated and replaced by cbQosPoliceViolatedPkt64 in CISCO-CLASS-BASED-QOS-MIB.")


class _CportQosIndexTypeNew_Type(Integer32):
    """Custom type cportQosIndexTypeNew based on Integer32"""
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
        *(("none", 1),
          ("dscp", 2),
          ("ipPrecedence", 3),
          ("cos", 4),
          ("police", 5))
    )


_CportQosIndexTypeNew_Type.__name__ = "Integer32"
_CportQosIndexTypeNew_Object = MibScalar
cportQosIndexTypeNew = _CportQosIndexTypeNew_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 3),
    _CportQosIndexTypeNew_Type()
)
cportQosIndexTypeNew.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cportQosIndexTypeNew.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosIndexTypeNew.setDescription("This object specifies the sorting mechanism used to collect and store the statistical QoS information. This object value is device dependent. This object is deprecated since cbQosIndex is deprecated.")
_CportQosInVlanStatsTable_Object = MibTable
cportQosInVlanStatsTable = _CportQosInVlanStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 4)
)
if mibBuilder.loadTexts:
    cportQosInVlanStatsTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosInVlanStatsTable.setDescription("This table specifies QoS port related ingress statistical information. The type of information is controlled by the cportQosIndexTypeNew object. This table is deprecated. Stats for service policy attached to vlan on a trunk or multi-vlan access port can be accessed in same fashion as described in description of in cportQosStatsTable. In Step 1 of description, when cbQosPolicyIndex is obtained from lookup of cbQosInterfacePolicyEntry using ifIndex, this is indexed into CbQosServicePolicyEntry to obtain the cbQosVlanIndex for this policy instance. If this matches, then cbQosPolicyIndex can be used to lookup the stats in same fashion as mentioned in step 2-5 mentioned in the description of cportQosStatsTable.")
_CportQosInVlanStatsEntry_Object = MibTableRow
cportQosInVlanStatsEntry = _CportQosInVlanStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 4, 1)
)
cportQosInVlanStatsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-VTP-MIB", "vtpVlanIndex"),
    (0, "CISCO-PORT-QOS-MIB", "cportQosIndex"),
)
if mibBuilder.loadTexts:
    cportQosInVlanStatsEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosInVlanStatsEntry.setDescription("It exists an entry in this table for each port on which QoS is configured per port and per VLAN. This object is deprecated for the same reason mentioned in description of cportQosInVlanStatsTable.")
_CportQosVlanInProfPolicyPkts_Type = Counter64
_CportQosVlanInProfPolicyPkts_Object = MibTableColumn
cportQosVlanInProfPolicyPkts = _CportQosVlanInProfPolicyPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 4, 1, 1),
    _CportQosVlanInProfPolicyPkts_Type()
)
cportQosVlanInProfPolicyPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosVlanInProfPolicyPkts.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosVlanInProfPolicyPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cportQosVlanInProfPolicyPkts.setDescription("The count of packets that are within the policer profile limit configured for this policy. This object is deprecated and replaced by cbQosPoliceConformedPkt64 in CISCO-CLASS-BASED-QOS-MIB.")
_CportQosVlanOutOfProfPolicyPkts_Type = Counter64
_CportQosVlanOutOfProfPolicyPkts_Object = MibTableColumn
cportQosVlanOutOfProfPolicyPkts = _CportQosVlanOutOfProfPolicyPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 4, 1, 2),
    _CportQosVlanOutOfProfPolicyPkts_Type()
)
cportQosVlanOutOfProfPolicyPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosVlanOutOfProfPolicyPkts.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosVlanOutOfProfPolicyPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cportQosVlanOutOfProfPolicyPkts.setDescription("The count of packets that exceeds the policer profile limit configured for this policy. This object is deprecated and replaced by cbQosPoliceExceededPkt64 in CISCO-CLASS-BASED-QOS-MIB.")
_CportQosVlanInProfPolicyOctets_Type = Counter64
_CportQosVlanInProfPolicyOctets_Object = MibTableColumn
cportQosVlanInProfPolicyOctets = _CportQosVlanInProfPolicyOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 4, 1, 3),
    _CportQosVlanInProfPolicyOctets_Type()
)
cportQosVlanInProfPolicyOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosVlanInProfPolicyOctets.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosVlanInProfPolicyOctets.setUnits("octets")
if mibBuilder.loadTexts:
    cportQosVlanInProfPolicyOctets.setDescription("The count of octets that are within the policer profile limit configured for this policy. This object is deprecated and replaced by cbQosPoliceConformedByte64 in CISCO-CLASS-BASED-QOS-MIB.")
_CportQosVlanOutOfProfPolicyOctets_Type = Counter64
_CportQosVlanOutOfProfPolicyOctets_Object = MibTableColumn
cportQosVlanOutOfProfPolicyOctets = _CportQosVlanOutOfProfPolicyOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 4, 1, 4),
    _CportQosVlanOutOfProfPolicyOctets_Type()
)
cportQosVlanOutOfProfPolicyOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosVlanOutOfProfPolicyOctets.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosVlanOutOfProfPolicyOctets.setUnits("octets")
if mibBuilder.loadTexts:
    cportQosVlanOutOfProfPolicyOctets.setDescription("The count of octets that exceed the policer profile limit configured for this policy. This object is deprecated and replaced by cbQosPoliceExceededByte64 in CISCO-CLASS-BASED-QOS-MIB.")
_CportQosVlanViolateProfPolicyPkts_Type = Counter64
_CportQosVlanViolateProfPolicyPkts_Object = MibTableColumn
cportQosVlanViolateProfPolicyPkts = _CportQosVlanViolateProfPolicyPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 4, 1, 5),
    _CportQosVlanViolateProfPolicyPkts_Type()
)
cportQosVlanViolateProfPolicyPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosVlanViolateProfPolicyPkts.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosVlanViolateProfPolicyPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cportQosVlanViolateProfPolicyPkts.setDescription("The count of packets that violate the policer profile limit configured for this policy. This object is deprecated and replaced by cbQosPoliceViolatedPkt64 in CISCO-CLASS-BASED-QOS-MIB.")
_CportQosVlanViolateProfPolicyOctets_Type = Counter64
_CportQosVlanViolateProfPolicyOctets_Object = MibTableColumn
cportQosVlanViolateProfPolicyOctets = _CportQosVlanViolateProfPolicyOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 4, 1, 6),
    _CportQosVlanViolateProfPolicyOctets_Type()
)
cportQosVlanViolateProfPolicyOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosVlanViolateProfPolicyOctets.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosVlanViolateProfPolicyOctets.setUnits("octets")
if mibBuilder.loadTexts:
    cportQosVlanViolateProfPolicyOctets.setDescription("The count of octets that violate the policer profile limit configured for this policy. This object is deprecated and replaced by cbQosPoliceViolatedByte64 in CISCO-CLASS-BASED-QOS-MIB.")
_CportQosEgressQueueStatsTable_Object = MibTable
cportQosEgressQueueStatsTable = _CportQosEgressQueueStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 5)
)
if mibBuilder.loadTexts:
    cportQosEgressQueueStatsTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosEgressQueueStatsTable.setDescription("This table specifies QoS related statistical information for egress queues on each port. The agent will add an entry in this table for each queue, threshold and port. This object is deprecated. Port specific queueing info can be obtained from cbQosQueueingCfgTable and cbQosQueueingStatsTable if port contains policy with queueing action. The process to obtain this info is similar to what is described in cportQosStatsTable: Step 1: Use ifIndex and cbQosPolicyDirection to lookup cbQosInterfacePolicyEntry and obtain cbQosIFPolicyIndex which is same as cbQosPolicyIndex. Step 2: Index cbQosPolicyIndex into cbQosObjectsTable and obtain all entries corresponding to this policy instance of cbQosPolicyIndex. Step 3: With the obtained entries, filter the ones with action as 'queueing' in cbQosObjectsType. Step 4: Collect all cbQosObjectsIndex and cbQosConfigIndex for all such filtered entries. Step 5: To get queueing stats : Index cbQosPolicyIndex and cbQosObjectsIndex into cbQosQueueingStatsTable To get queueing config : Index cbQosConfigIndex into cbQosQueueingCfgTable.")
_CportQosEgressQueueStatsEntry_Object = MibTableRow
cportQosEgressQueueStatsEntry = _CportQosEgressQueueStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 5, 1)
)
cportQosEgressQueueStatsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-PORT-QOS-MIB", "cportQosQueueId"),
    (0, "CISCO-PORT-QOS-MIB", "cportQosQueueThreshold"),
)
if mibBuilder.loadTexts:
    cportQosEgressQueueStatsEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosEgressQueueStatsEntry.setDescription("A conceptual row in cportQosEgressQueueStatsTable. ` This object is deprecated for the same reason as mentioned in description of cportQosEgressQueueStatsTable.")


class _CportQosQueueId_Type(Unsigned32):
    """Custom type cportQosQueueId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CportQosQueueId_Type.__name__ = "Unsigned32"
_CportQosQueueId_Object = MibTableColumn
cportQosQueueId = _CportQosQueueId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 5, 1, 1),
    _CportQosQueueId_Type()
)
cportQosQueueId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cportQosQueueId.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosQueueId.setDescription("This object identifies the queue ID of this port for which QoS statistics are collected. For example, if a port has 4 queues, this index value can be 1,2,3,4. This object is deprecated and has no direct replacement object. Queue id is no longer needed to get queueing action config as described in description of cportQosEgressQueueStatsTable.")


class _CportQosQueueThreshold_Type(Unsigned32):
    """Custom type cportQosQueueThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CportQosQueueThreshold_Type.__name__ = "Unsigned32"
_CportQosQueueThreshold_Object = MibTableColumn
cportQosQueueThreshold = _CportQosQueueThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 5, 1, 2),
    _CportQosQueueThreshold_Type()
)
cportQosQueueThreshold.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cportQosQueueThreshold.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosQueueThreshold.setDescription("This object identifies the threshold number of the queue threshold associated with this queue. A queue can have more than one threshold. For example, if a queue has 3 thresholds, this index could be 1,2,3. This object is deprecated and has no direct replacement.")
_CportQosQueueEnqueuePkts_Type = Counter64
_CportQosQueueEnqueuePkts_Object = MibTableColumn
cportQosQueueEnqueuePkts = _CportQosQueueEnqueuePkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 5, 1, 3),
    _CportQosQueueEnqueuePkts_Type()
)
cportQosQueueEnqueuePkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosQueueEnqueuePkts.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosQueueEnqueuePkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cportQosQueueEnqueuePkts.setDescription("This object indicates the number of egress packets that have been enqueued for this queue and threshold. This object is deprecated and replaced by cbQosQueueingCurrentQDepth in CISCO-CLASS-BASED-QOS-MIB.")
_CportQosQueueDropPkts_Type = Counter64
_CportQosQueueDropPkts_Object = MibTableColumn
cportQosQueueDropPkts = _CportQosQueueDropPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 5, 1, 4),
    _CportQosQueueDropPkts_Type()
)
cportQosQueueDropPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosQueueDropPkts.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosQueueDropPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cportQosQueueDropPkts.setDescription("This object indicates the number of egress packets that have been dropped for this queue and threshold. This object is deprecated and replaced by cbQosQueueingDiscardPkt64 in CISCO-CLASS-BASED-QOS-MIB.")
_CportQosClassEgressStatsTable_Object = MibTable
cportQosClassEgressStatsTable = _CportQosClassEgressStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 6)
)
if mibBuilder.loadTexts:
    cportQosClassEgressStatsTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosClassEgressStatsTable.setDescription("This table specifies egress QoS related statistical information for classes associated with an egress QoS policy. Each queue on a port is uniquely mapped to a class in an egress QoS policy. This table provides the statistical information for each class-queue on each port. The agent will add an entry in this table for each queue and threshold on a port associated with a class. This object is deprecated by corresponding class based table in CISCO-CLASS-BASED-QOS-MIB-MIB. Same information can be obtained from cbQosCMStatsTable and cbQosCMCfgTable. To access a port specific class configuration and stats, following steps can be followed: Step 1: Use ifIndex and cbQosPolicyDirection='output' to lookup cbQosInterfacePolicyEntry and obtain cbQosIFPolicyIndex which is same as cbQosPolicyIndex. Step 2: Index cbQosPolicyIndex into cbQosObjectsTable and obtain all entries corresponding to this policy instance of cbQosPolicyIndex. Step 3: With the obtained entries, filter the ones with object type as 'classmap' in cbQosObjectsType. Step 4: Collect all cbQosObjectsIndex and cbQosConfigIndex for all such filtered entries. Step 5: To get queueing stats : Index cbQosPolicyIndex and cbQosObjectsIndex into cbQosCMStatsTable To get queueing config : Index cbQosConfigIndex into cbQosCMCfgTable.")
_CportQosClassEgressStatsEntry_Object = MibTableRow
cportQosClassEgressStatsEntry = _CportQosClassEgressStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 6, 1)
)
cportQosClassEgressStatsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-PORT-QOS-MIB", "cportQosClassId"),
    (0, "CISCO-PORT-QOS-MIB", "cportQosClassThreshold"),
)
if mibBuilder.loadTexts:
    cportQosClassEgressStatsEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosClassEgressStatsEntry.setDescription("A conceptual row in cportQosClassEgressStatsTable. This object is deprecated for the same reason as mentioned in cportQosClassEgressStatsTable.")


class _CportQosClassId_Type(Unsigned32):
    """Custom type cportQosClassId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CportQosClassId_Type.__name__ = "Unsigned32"
_CportQosClassId_Object = MibTableColumn
cportQosClassId = _CportQosClassId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 6, 1, 1),
    _CportQosClassId_Type()
)
cportQosClassId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cportQosClassId.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosClassId.setDescription("This object identifies the class-ID of the class in an egress policy for which QoS statistics are being collected. Each queue on a port is uniquely mapped to a class in an egress policy. Each class in a policy is uniquely identified by a class-ID. A value of 0 indicates the default queue/class-default. This object is deprecated and no direct mapping is available. All classes must be referred to by name, cbQosCMName, in CISCO-CLASS-BASED-QOS-MIB.")


class _CportQosClassThreshold_Type(Unsigned32):
    """Custom type cportQosClassThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CportQosClassThreshold_Type.__name__ = "Unsigned32"
_CportQosClassThreshold_Object = MibTableColumn
cportQosClassThreshold = _CportQosClassThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 6, 1, 2),
    _CportQosClassThreshold_Type()
)
cportQosClassThreshold.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cportQosClassThreshold.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosClassThreshold.setUnits("Number of buffers")
if mibBuilder.loadTexts:
    cportQosClassThreshold.setDescription("This object identifies the tail-drop queue thresholds value on a class-queue on a port. These values can either be the default value or each could be an explicitly configured value. For example, if a queue has 3 thresholds, 16, 64 and 256, this index value for each threshold would be 16, 64, 256 respectively. This object is deprecated for the same reason as mentioned in cportQosClassEgressStatsTable. There is no mapping for this object.")
_CportQosClassName_Type = SnmpAdminString
_CportQosClassName_Object = MibTableColumn
cportQosClassName = _CportQosClassName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 6, 1, 3),
    _CportQosClassName_Type()
)
cportQosClassName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosClassName.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosClassName.setDescription("This object indicates the class name that is associated with the class-ID indicated by the cportQosClassId object. This object is deprecated and replaced by cbQosCMName in CISCO-CLASS-BASED-QOS-MIB. This object is deprecated for the same reason as mentioned in cportQosClassEgressStatsTable.")
_CportQosClassEnqueuePkts_Type = Counter64
_CportQosClassEnqueuePkts_Object = MibTableColumn
cportQosClassEnqueuePkts = _CportQosClassEnqueuePkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 6, 1, 4),
    _CportQosClassEnqueuePkts_Type()
)
cportQosClassEnqueuePkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosClassEnqueuePkts.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosClassEnqueuePkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cportQosClassEnqueuePkts.setDescription("This object indicates the number of egress packets that have been enqueued for this queue and threshold. This object is deprecated for the same reason as mentioned in cportQosClassEgressStatsTable. The equivalent info can be obtained from cbQosCMPrePolicyPkt64- cbQosCMDropPkt64. Access of cbQosCMPrePolicyPkt64- cbQosCMDropPkt64, can de done as described in description of cportQosClassEgressStatsTable.")
_CportQosClassDropPkts_Type = Counter64
_CportQosClassDropPkts_Object = MibTableColumn
cportQosClassDropPkts = _CportQosClassDropPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 6, 1, 5),
    _CportQosClassDropPkts_Type()
)
cportQosClassDropPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosClassDropPkts.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosClassDropPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cportQosClassDropPkts.setDescription("This object indicates the number of egress packets that have been dropped for this queue and threshold. This object is deprecated and replaced by cbQosCMDropPkt64 in CISCO-CLASS-BASED-QOS-MIB. This object is deprecated for the same reason as mentioned in cportQosClassEgressStatsTable.")
_CportQosClassDiscontinuityTime_Type = TimeStamp
_CportQosClassDiscontinuityTime_Object = MibTableColumn
cportQosClassDiscontinuityTime = _CportQosClassDiscontinuityTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 6, 1, 6),
    _CportQosClassDiscontinuityTime_Type()
)
cportQosClassDiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosClassDiscontinuityTime.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosClassDiscontinuityTime.setDescription("The value of sysUpTime on the most recent occasion at which any of this entry's counter experienced a discontinuity. If discontinuities have not occurred since the last re-initialization of the local management subsystem, then this object contains a zero value. This object is deprecated for the same reason as mentioned in cportQosClassEgressStatsTable. Generic platform independent counters in CISCO-CLASS-BASED-QOS-MIB should be used instead of platform dependent objects in this MIB. There is no direct mapping available for object.")
_CportQosClassIngressStatsTable_Object = MibTable
cportQosClassIngressStatsTable = _CportQosClassIngressStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 7)
)
if mibBuilder.loadTexts:
    cportQosClassIngressStatsTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosClassIngressStatsTable.setDescription("This table specifies QoS related statistical information per port for ingress traffic belonging to QoS classes configured with an action that support statistics (for example: a policer). This object is deprecated by corresponding class based table in CISCO-CLASS-BASED-QOS-MIB-MIB. Same information can be obtained from cbQosPoliceStatsTable and cbQosCMCfgTable. To access a port specific class configuration and stats, following steps can be followed: Step 1: Use ifIndex and cbQosPolicyDirection='input' to lookup cbQosInterfacePolicyEntry and obtain cbQosIFPolicyIndex which is same as cbQosPolicyIndex. Step 2: Index cbQosPolicyIndex into cbQosObjectsTable and obtain all entries corresponding to this policy instance of cbQosPolicyIndex. Step 3: With the obtained entries, filter following: - For entries having 'classmap' in cbQosObjectsType, collect cbQosConfigIndex. - For entries having 'police' in cbQosObjectsType, collect cbQosObjectsIndex. Here the selected entries should be the ones which maps to cbQosParentObjectsIndex of the desired class. Step 4: Collect all cbQosObjectsIndex and cbQosConfigIndex for all such filtered entries. Step 5: To get policing stats : Index cbQosPolicyIndex and cbQosObjectsIndex into cbQosPoliceStatsTable To get class config : Index cbQosConfigIndex into cbQosCMCfgTable.")
_CportQosClassIngressStatsEntry_Object = MibTableRow
cportQosClassIngressStatsEntry = _CportQosClassIngressStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 7, 1)
)
cportQosClassIngressStatsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-PORT-QOS-MIB", "cportQosClassIdLevel1"),
    (0, "CISCO-PORT-QOS-MIB", "cportQosClassIdLevel2"),
)
if mibBuilder.loadTexts:
    cportQosClassIngressStatsEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosClassIngressStatsEntry.setDescription("A conceptual row in cportQosClassIngressStatsTable. An entry is added per port for ingress traffic belonging to QoS classes, indicated by cportQosClassIdLevel1 and cportQosClassIdLevel2, configured with an action that supports statistics. This object is deprecated for the same reason as mentioned in cportQosClassIngressStatsTable.")


class _CportQosClassIdLevel1_Type(Unsigned32):
    """Custom type cportQosClassIdLevel1 based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CportQosClassIdLevel1_Type.__name__ = "Unsigned32"
_CportQosClassIdLevel1_Object = MibTableColumn
cportQosClassIdLevel1 = _CportQosClassIdLevel1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 7, 1, 1),
    _CportQosClassIdLevel1_Type()
)
cportQosClassIdLevel1.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cportQosClassIdLevel1.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosClassIdLevel1.setDescription("This object identifies the class-ID of a class at the first (highest) level of a hierarchical policy. A value of 0 indicates class default. For a non-hierarchical policy, the value of this object is always 0. This object is deprecated for the same reason as mentioned in cportQosClassEgressStatsTable. There is no mapping for this object. All classes must be referred by class name object cbQosCMName of cbQosCMCfgEntry in CISCO-CLASS-BASED-QOS-MIB.")


class _CportQosClassIdLevel2_Type(Unsigned32):
    """Custom type cportQosClassIdLevel2 based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CportQosClassIdLevel2_Type.__name__ = "Unsigned32"
_CportQosClassIdLevel2_Object = MibTableColumn
cportQosClassIdLevel2 = _CportQosClassIdLevel2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 7, 1, 2),
    _CportQosClassIdLevel2_Type()
)
cportQosClassIdLevel2.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cportQosClassIdLevel2.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosClassIdLevel2.setDescription("This object identifies the class-ID of a class at the second level of a hierarchical policy, or at the first (only) level in a non-hierarchical policy. For a two level policy, this object identifies the class-ID at the second level of the policy. For a non-hierarchical/ single level policy this object identifies the class-ID of a class at the first (only) level of the policy. A value of 0 indicates class default. This object is deprecated for the same reason as mentioned in cportQosClassEgressStatsTable. There is no mapping for this object. All classes must be referred by class name object cbQosCMName of cbQosCMCfgEntry in CISCO-CLASS-BASED-QOS-MIB.")
_CportQosClassNameLevel1_Type = SnmpAdminString
_CportQosClassNameLevel1_Object = MibTableColumn
cportQosClassNameLevel1 = _CportQosClassNameLevel1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 7, 1, 3),
    _CportQosClassNameLevel1_Type()
)
cportQosClassNameLevel1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosClassNameLevel1.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosClassNameLevel1.setDescription("This object indicates the class name that is associated with the class-ID indicated by the cportQosClassIdLevel1 object. This object is deprecated and replaced by cbQosCMName in CbQosCMCfgEntry in CISCO-CLASS-BASED-QOS-MIB.")
_CportQosClassNameLevel2_Type = SnmpAdminString
_CportQosClassNameLevel2_Object = MibTableColumn
cportQosClassNameLevel2 = _CportQosClassNameLevel2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 7, 1, 4),
    _CportQosClassNameLevel2_Type()
)
cportQosClassNameLevel2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosClassNameLevel2.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosClassNameLevel2.setDescription("This object indicates the class name that is associated with the class-ID indicated by the cportQosClassIdLevel2 object. This object is deprecated for the same reason as mentioned in cportQosClassEgressStatsTable. This object can be mapped to cbQosCMName of cbQosCMCfgEntry which uniquely identifies a class. To lookup level 2 of hierarchical policy, cbQosConfigIndex chosen should belong to row having appropriate cbQosParentObjectsIndex.")
_CportQosPoliceConformPkts_Type = Counter64
_CportQosPoliceConformPkts_Object = MibTableColumn
cportQosPoliceConformPkts = _CportQosPoliceConformPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 7, 1, 5),
    _CportQosPoliceConformPkts_Type()
)
cportQosPoliceConformPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosPoliceConformPkts.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosPoliceConformPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cportQosPoliceConformPkts.setDescription("This object indicates the number of ingress packets that conforms to the policing rate for traffic belonging to the classes indicated by the cportQosClassIdLevel1 and cportQosClassIdLevel2 indices. This object is deprecated for the same reason as mentioned in cportQosClassEgressStatsTable. This object can be mapped to cbQosPoliceConformedPkt64 in CISCO-CLASS-BASED-QOS-MIB.")
_CportQosPoliceConformOctets_Type = Counter64
_CportQosPoliceConformOctets_Object = MibTableColumn
cportQosPoliceConformOctets = _CportQosPoliceConformOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 7, 1, 6),
    _CportQosPoliceConformOctets_Type()
)
cportQosPoliceConformOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosPoliceConformOctets.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosPoliceConformOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    cportQosPoliceConformOctets.setDescription("This object indicates the number of ingress octets that conforms to the policing rate for traffic belonging to the classes indicated by the cportQosClassIdLevel1 and cportQosClassIdLevel2 indices. This object is deprecated for the same reason as mentioned in cportQosClassEgressStatsTable. This object can be mapped to cbQosPoliceConformedByte64 in CISCO-CLASS-BASED-QOS-MIB.")
_CportQosPoliceExceedPkts_Type = Counter64
_CportQosPoliceExceedPkts_Object = MibTableColumn
cportQosPoliceExceedPkts = _CportQosPoliceExceedPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 7, 1, 7),
    _CportQosPoliceExceedPkts_Type()
)
cportQosPoliceExceedPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosPoliceExceedPkts.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosPoliceExceedPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cportQosPoliceExceedPkts.setDescription("This object indicates the number of ingress packets that exceeds the policing rate for traffic belonging to the classes indicated by the cportQosClassIdLevel1 and cportQosClassIdLevel2 indices. This object is deprecated for the same reason as mentioned in cportQosClassEgressStatsTable. This object can be mapped to cbQosPoliceExceededPkt64 in CISCO-CLASS-BASED-QOS-MIB.")
_CportQosPoliceExceedOctets_Type = Counter64
_CportQosPoliceExceedOctets_Object = MibTableColumn
cportQosPoliceExceedOctets = _CportQosPoliceExceedOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 7, 1, 8),
    _CportQosPoliceExceedOctets_Type()
)
cportQosPoliceExceedOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosPoliceExceedOctets.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosPoliceExceedOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    cportQosPoliceExceedOctets.setDescription("This object indicates the number of ingress octets that exceeds the policing rate for traffic belonging to the classes indicated by the cportQosClassIdLevel1 and cportQosClassIdLevel2 indices. This object is deprecated for the same reason as mentioned in cportQosClassEgressStatsTable. This object can be mapped to cbQosPoliceExceededPkt64 in CISCO-CLASS-BASED-QOS-MIB.")
_CportQosPoliceViolatePkts_Type = Counter64
_CportQosPoliceViolatePkts_Object = MibTableColumn
cportQosPoliceViolatePkts = _CportQosPoliceViolatePkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 7, 1, 9),
    _CportQosPoliceViolatePkts_Type()
)
cportQosPoliceViolatePkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosPoliceViolatePkts.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosPoliceViolatePkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cportQosPoliceViolatePkts.setDescription("This object indicates the number of ingress packets that violates the policing rate for traffic belonging to the classes indicated by the cportQosClassIdLevel1 and cportQosClassIdLevel2 indices. This object is deprecated for the same reason as mentioned in cportQosClassEgressStatsTable. This object can be mapped to cbQosPoliceViolatedPkt64 in CISCO-CLASS-BASED-QOS-MIB.")
_CportQosPoliceViolateOctets_Type = Counter64
_CportQosPoliceViolateOctets_Object = MibTableColumn
cportQosPoliceViolateOctets = _CportQosPoliceViolateOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 7, 1, 10),
    _CportQosPoliceViolateOctets_Type()
)
cportQosPoliceViolateOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosPoliceViolateOctets.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosPoliceViolateOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    cportQosPoliceViolateOctets.setDescription("This object indicates the number of ingress octets that violates the policing rate for traffic belonging to the classes indicated by the cportQosClassIdLevel1 and cportQosClassIdLevel2 indices. This object is deprecated for the same reason as mentioned in cportQosClassEgressStatsTable. This object can be mapped to cbQosPoliceViolatedByte64 in CISCO-CLASS-BASED-QOS-MIB.")
_CportQosPoliceConformRate_Type = Gauge32
_CportQosPoliceConformRate_Object = MibTableColumn
cportQosPoliceConformRate = _CportQosPoliceConformRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 7, 1, 11),
    _CportQosPoliceConformRate_Type()
)
cportQosPoliceConformRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosPoliceConformRate.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosPoliceConformRate.setUnits("bits per second")
if mibBuilder.loadTexts:
    cportQosPoliceConformRate.setDescription("This object indicates the rate of ingress packets that conforms to the policing rate for traffic belonging to the classes indicated by the cportQosClassIdLevel1 and cportQosClassIdLevel2 indices. This object is deprecated for the same reason as mentioned in cportQosClassEgressStatsTable. This object can be mapped to cbQosPoliceConformedBitRate in CISCO-CLASS-BASED-QOS-MIB.")
_CportQosPoliceExceedRate_Type = Gauge32
_CportQosPoliceExceedRate_Object = MibTableColumn
cportQosPoliceExceedRate = _CportQosPoliceExceedRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 7, 1, 12),
    _CportQosPoliceExceedRate_Type()
)
cportQosPoliceExceedRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosPoliceExceedRate.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosPoliceExceedRate.setUnits("bits per second")
if mibBuilder.loadTexts:
    cportQosPoliceExceedRate.setDescription("This object indicates the rate of ingress packets that exceeds the policing for traffic belonging to the classes indicated by the cportQosClassIdLevel1 and cportQosClassIdLevel2 indices. This object is deprecated for the same reason as mentioned in cportQosClassEgressStatsTable. This object can be mapped to cbQosPoliceExceedBitRate in CISCO-CLASS-BASED-QOS-MIB.")
_CportQosPoliceViolateRate_Type = Gauge32
_CportQosPoliceViolateRate_Object = MibTableColumn
cportQosPoliceViolateRate = _CportQosPoliceViolateRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 7, 1, 13),
    _CportQosPoliceViolateRate_Type()
)
cportQosPoliceViolateRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosPoliceViolateRate.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosPoliceViolateRate.setUnits("bits per second")
if mibBuilder.loadTexts:
    cportQosPoliceViolateRate.setDescription("This object indicates the rate of ingress packets that violates the policing for traffic belonging to the classes indicated by the cportQosClassIdLevel1 and cportQosClassIdLevel2 indices. This object is deprecated for the same reason as mentioned in cportQosClassEgressStatsTable. This object can be mapped to cbQosPoliceViolateBitRate in CISCO-CLASS-BASED-QOS-MIB.")
_CportQosPoliceDiscontinuityTime_Type = TimeStamp
_CportQosPoliceDiscontinuityTime_Object = MibTableColumn
cportQosPoliceDiscontinuityTime = _CportQosPoliceDiscontinuityTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 7, 1, 14),
    _CportQosPoliceDiscontinuityTime_Type()
)
cportQosPoliceDiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosPoliceDiscontinuityTime.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosPoliceDiscontinuityTime.setDescription("The value of sysUpTime on the most recent occasion at which any of this entry's counter experienced a discontinuity. If discontinuities have not occurred since the last re-initialization of the local management subsystem, then this object contains a zero value. This object is deprecated for the same reason as mentioned in cportQosClassEgressStatsTable. There is no direct object mapped for this object.")
_CportQosDscpStatsTable_Object = MibTable
cportQosDscpStatsTable = _CportQosDscpStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 8)
)
if mibBuilder.loadTexts:
    cportQosDscpStatsTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosDscpStatsTable.setDescription("This table indicates QoS related statistical DSCP information. The statistics are collected per physical port and DSCP value. This object is deprecated. Customers should move to using generic policy based counters provided by CISCO-CLASS-BASED-QOS-MIB-MIB instead of using platform specific objects. One way to obtain port specific dscp counters would be to configure a policy with class having match on desired dscp value and no action under it. Then counters in cbQosCMStatsTable can be used to infer the packet counts in ingress and egress direction.")
_CportQosDscpStatsEntry_Object = MibTableRow
cportQosDscpStatsEntry = _CportQosDscpStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 8, 1)
)
cportQosDscpStatsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-PORT-QOS-MIB", "cportQosDscpValue"),
)
if mibBuilder.loadTexts:
    cportQosDscpStatsEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosDscpStatsEntry.setDescription("A conceptual row in cportQosDscpStatsTable. There is an entry in this table for each port and each DSCP value. This object is deprecated. The reason of deprecation and the alternative of obtaining same information are mentioned in cportQosDscpStatsTable.")
_CportQosDscpValue_Type = Dscp
_CportQosDscpValue_Object = MibTableColumn
cportQosDscpValue = _CportQosDscpValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 8, 1, 1),
    _CportQosDscpValue_Type()
)
cportQosDscpValue.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cportQosDscpValue.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosDscpValue.setDescription("This object identifies the DSCP value for incoming or outgoing packets. This object is deprecated. The reason of deprecation and the alternative of obtaining same information are mentioned in cportQosDscpStatsTable.")
_CportQosDscpIngressPkts_Type = Counter64
_CportQosDscpIngressPkts_Object = MibTableColumn
cportQosDscpIngressPkts = _CportQosDscpIngressPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 8, 1, 2),
    _CportQosDscpIngressPkts_Type()
)
cportQosDscpIngressPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosDscpIngressPkts.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosDscpIngressPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cportQosDscpIngressPkts.setDescription("This object indicates the number of ingress packets whose DSCP value matched the value of the cportQosDscpValue object. This object is deprecated. The reason of deprecation and the alternative of obtaining same information are mentioned in cportQosDscpStatsTable.")
_CportQosDscpIngressOctets_Type = Counter64
_CportQosDscpIngressOctets_Object = MibTableColumn
cportQosDscpIngressOctets = _CportQosDscpIngressOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 8, 1, 3),
    _CportQosDscpIngressOctets_Type()
)
cportQosDscpIngressOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosDscpIngressOctets.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosDscpIngressOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    cportQosDscpIngressOctets.setDescription("This object indicates the number of ingress octets whose DSCP value matched the value of the cportQosDscpValue object. This object is deprecated. The reason of deprecation and the alternative of obtaining same information are mentioned in cportQosDscpStatsTable.")
_CportQosDscpEgressPkts_Type = Counter64
_CportQosDscpEgressPkts_Object = MibTableColumn
cportQosDscpEgressPkts = _CportQosDscpEgressPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 8, 1, 4),
    _CportQosDscpEgressPkts_Type()
)
cportQosDscpEgressPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosDscpEgressPkts.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosDscpEgressPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cportQosDscpEgressPkts.setDescription("This object indicates the number of egress packets whose DSCP value matched the value of the cportQosDscpValue object. This object is deprecated. The reason of deprecation and the alternative of obtaining same information are mentioned in cportQosDscpStatsTable.")
_CportQosDscpEgressOctets_Type = Counter64
_CportQosDscpEgressOctets_Object = MibTableColumn
cportQosDscpEgressOctets = _CportQosDscpEgressOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 8, 1, 5),
    _CportQosDscpEgressOctets_Type()
)
cportQosDscpEgressOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosDscpEgressOctets.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosDscpEgressOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    cportQosDscpEgressOctets.setDescription("This object indicates the number of egress octets whose DSCP value matched the value of the cportQosDscpValue object. This object is deprecated. The reason of deprecation and the alternative of obtaining same information are mentioned in cportQosDscpStatsTable.")
_CportQosCosStatsTable_Object = MibTable
cportQosCosStatsTable = _CportQosCosStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 9)
)
if mibBuilder.loadTexts:
    cportQosCosStatsTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosCosStatsTable.setDescription("This table indicates QoS related statistical COS information. The statistics are collected per physical port and COS value. This object is deprecated. Customers should move to using generic independent counters provided by CISCO-CLASS-BASED-QOS-MIB-MIB instead of using platform specific objects. One way to obtain port specific dscp counters would be to configure a policy with class having match on desired cos value and no action under it. Then counters in cbQosCMStatsTable can be used to infer the packet counts in ingress and egress direction.")
_CportQosCosStatsEntry_Object = MibTableRow
cportQosCosStatsEntry = _CportQosCosStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 9, 1)
)
cportQosCosStatsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-PORT-QOS-MIB", "cportQosCosValue"),
)
if mibBuilder.loadTexts:
    cportQosCosStatsEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosCosStatsEntry.setDescription("A conceptual row in cportQosCosStatsTable. There is an entry in this table for each port and each COS value. This object is deprecated. The reason of deprecation and the alternative of obtaining same information are mentioned in cportQosCosStatsTable.")
_CportQosCosValue_Type = QosLayer2Cos
_CportQosCosValue_Object = MibTableColumn
cportQosCosValue = _CportQosCosValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 9, 1, 1),
    _CportQosCosValue_Type()
)
cportQosCosValue.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cportQosCosValue.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosCosValue.setDescription("This object identifies the COS value for each received or sent packet. This object is deprecated. The reason of deprecation and the alternative of obtaining same information are mentioned in cportQosCosStatsTable.")
_CportQosCosIngressPkts_Type = Counter64
_CportQosCosIngressPkts_Object = MibTableColumn
cportQosCosIngressPkts = _CportQosCosIngressPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 9, 1, 2),
    _CportQosCosIngressPkts_Type()
)
cportQosCosIngressPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosCosIngressPkts.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosCosIngressPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cportQosCosIngressPkts.setDescription("This object indicates the number of ingress packets whose COS value matched the value of the cportQosCosValue object. This object is deprecated. The reason of deprecation and the alternative of obtaining same information are mentioned in cportQosCosStatsTable.")
_CportQosCosIngressOctets_Type = Counter64
_CportQosCosIngressOctets_Object = MibTableColumn
cportQosCosIngressOctets = _CportQosCosIngressOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 9, 1, 3),
    _CportQosCosIngressOctets_Type()
)
cportQosCosIngressOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosCosIngressOctets.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosCosIngressOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    cportQosCosIngressOctets.setDescription("This object indicates the number of ingress octets whose COS value matched the value of the cportQosCosValue object. This object is deprecated. The reason of deprecation and the alternative of obtaining same information are mentioned in cportQosCosStatsTable.")
_CportQosCosEgressPkts_Type = Counter64
_CportQosCosEgressPkts_Object = MibTableColumn
cportQosCosEgressPkts = _CportQosCosEgressPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 9, 1, 4),
    _CportQosCosEgressPkts_Type()
)
cportQosCosEgressPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosCosEgressPkts.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosCosEgressPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cportQosCosEgressPkts.setDescription("This object indicates the number of egress packets whose COS value matched the value of the cportQosCosValue object. This object is deprecated. The reason of deprecation and the alternative of obtaining same information are mentioned in cportQosCosStatsTable.")
_CportQosCosEgressOctets_Type = Counter64
_CportQosCosEgressOctets_Object = MibTableColumn
cportQosCosEgressOctets = _CportQosCosEgressOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 1, 3, 9, 1, 5),
    _CportQosCosEgressOctets_Type()
)
cportQosCosEgressOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cportQosCosEgressOctets.setStatus("deprecated")
if mibBuilder.loadTexts:
    cportQosCosEgressOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    cportQosCosEgressOctets.setDescription("This object indicates the number of egress octets whose COS value matched the value of the cportQosCosValue object. This object is deprecated. The reason of deprecation and the alternative of obtaining same information are mentioned in cportQosCosStatsTable.")
_CiscoPortQosMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoPortQosMIBNotifications = _CiscoPortQosMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 2)
)
_CiscoPortQosMIBConformance_ObjectIdentity = ObjectIdentity
ciscoPortQosMIBConformance = _CiscoPortQosMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 3)
)
_CiscoPortQosMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoPortQosMIBCompliances = _CiscoPortQosMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 3, 1)
)
_CiscoPortQosMIBGroups_ObjectIdentity = ObjectIdentity
ciscoPortQosMIBGroups = _CiscoPortQosMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 3, 2)
)

# Managed Objects groups

ciscoPortQosMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 3, 2, 1)
)
ciscoPortQosMIBGroup.setObjects(
      *(("CISCO-PORT-QOS-MIB", "cportQosRLConfigEnable"),
        ("CISCO-PORT-QOS-MIB", "cportQosRLConfigRate"),
        ("CISCO-PORT-QOS-MIB", "cportQosRLConfigBurstSize"),
        ("CISCO-PORT-QOS-MIB", "cportQosTSConfigEnable"),
        ("CISCO-PORT-QOS-MIB", "cportQosTSConfigRate"),
        ("CISCO-PORT-QOS-MIB", "cportQosTSConfigBurstSize"))
)
if mibBuilder.loadTexts:
    ciscoPortQosMIBGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoPortQosMIBGroup.setDescription("A collection of objects providing Port QoS features. This object is deprecated since all the objects in this MIB file is being deprecated.")

ciscoPortQosStatsMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 3, 2, 2)
)
ciscoPortQosStatsMIBGroup.setObjects(
      *(("CISCO-PORT-QOS-MIB", "cportQosIndexType"),
        ("CISCO-PORT-QOS-MIB", "cportQosPrePolicyPkts"),
        ("CISCO-PORT-QOS-MIB", "cportQosPrePolicyOctets"),
        ("CISCO-PORT-QOS-MIB", "cportQosPostPolicyOctets"),
        ("CISCO-PORT-QOS-MIB", "cportQosPostPolicyPkts"),
        ("CISCO-PORT-QOS-MIB", "cportQosDropPkts"),
        ("CISCO-PORT-QOS-MIB", "cportQosDropOctets"),
        ("CISCO-PORT-QOS-MIB", "cportQosClassifiedOctets"),
        ("CISCO-PORT-QOS-MIB", "cportQosClassifiedPkts"))
)
if mibBuilder.loadTexts:
    ciscoPortQosStatsMIBGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoPortQosStatsMIBGroup.setDescription("A collection of objects providing per Port QoS statistics. Replaced by: ciscoPortQosStatsMIBGroupRev1. This object is deprecated since all the objects in this MIB file is being deprecated")

ciscoPortQosStatsMIBGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 3, 2, 3)
)
ciscoPortQosStatsMIBGroupRev1.setObjects(
      *(("CISCO-PORT-QOS-MIB", "cportQosIndexType"),
        ("CISCO-PORT-QOS-MIB", "cportQosPrePolicyPkts"),
        ("CISCO-PORT-QOS-MIB", "cportQosPrePolicyOctets"),
        ("CISCO-PORT-QOS-MIB", "cportQosPostPolicyOctets"),
        ("CISCO-PORT-QOS-MIB", "cportQosPostPolicyPkts"),
        ("CISCO-PORT-QOS-MIB", "cportQosDropPkts"),
        ("CISCO-PORT-QOS-MIB", "cportQosDropOctets"),
        ("CISCO-PORT-QOS-MIB", "cportQosClassifiedOctets"),
        ("CISCO-PORT-QOS-MIB", "cportQosClassifiedPkts"),
        ("CISCO-PORT-QOS-MIB", "cportQosNoChangePkts"),
        ("CISCO-PORT-QOS-MIB", "cportQosNoChangeOctets"))
)
if mibBuilder.loadTexts:
    ciscoPortQosStatsMIBGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoPortQosStatsMIBGroupRev1.setDescription("A collection of objects providing per Port QoS statistics. This object is deprecated since all the objects in this MIB file is being deprecated.")

ciscoPortQosStatsMIBGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 3, 2, 4)
)
ciscoPortQosStatsMIBGroupRev2.setObjects(
      *(("CISCO-PORT-QOS-MIB", "cportQosIndexTypeNew"),
        ("CISCO-PORT-QOS-MIB", "cportQosPrePolicyPkts"),
        ("CISCO-PORT-QOS-MIB", "cportQosPrePolicyOctets"),
        ("CISCO-PORT-QOS-MIB", "cportQosPostPolicyOctets"),
        ("CISCO-PORT-QOS-MIB", "cportQosPostPolicyPkts"),
        ("CISCO-PORT-QOS-MIB", "cportQosDropPkts"),
        ("CISCO-PORT-QOS-MIB", "cportQosDropOctets"),
        ("CISCO-PORT-QOS-MIB", "cportQosClassifiedOctets"),
        ("CISCO-PORT-QOS-MIB", "cportQosClassifiedPkts"),
        ("CISCO-PORT-QOS-MIB", "cportQosNoChangePkts"),
        ("CISCO-PORT-QOS-MIB", "cportQosNoChangeOctets"),
        ("CISCO-PORT-QOS-MIB", "cportQosInProfPolicyPkts"),
        ("CISCO-PORT-QOS-MIB", "cportQosOutOfProfPolicyPkts"))
)
if mibBuilder.loadTexts:
    ciscoPortQosStatsMIBGroupRev2.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoPortQosStatsMIBGroupRev2.setDescription("A collection of objects providing per Port QoS statistics. This object is deprecated since all the objects in this MIB file is being deprecated.")

ciscoPortQosStatsMIBGroupRev2Supp1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 3, 2, 5)
)
ciscoPortQosStatsMIBGroupRev2Supp1.setObjects(
      *(("CISCO-PORT-QOS-MIB", "cportQosVlanInProfPolicyPkts"),
        ("CISCO-PORT-QOS-MIB", "cportQosVlanOutOfProfPolicyPkts"))
)
if mibBuilder.loadTexts:
    ciscoPortQosStatsMIBGroupRev2Supp1.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoPortQosStatsMIBGroupRev2Supp1.setDescription("A collection of objects providing per Port QoS statistics. This object is deprecated since all the objects in this MIB file is being deprecated.")

ciscoPortQosStatsMIBGroupRev2Supp2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 3, 2, 6)
)
ciscoPortQosStatsMIBGroupRev2Supp2.setObjects(
      *(("CISCO-PORT-QOS-MIB", "cportQosInProfPolicyOctets"),
        ("CISCO-PORT-QOS-MIB", "cportQosOutOfProfPolicyOctets"),
        ("CISCO-PORT-QOS-MIB", "cportQosViolateProfPolicyPkts"),
        ("CISCO-PORT-QOS-MIB", "cportQosViolateProfPolicyOctets"))
)
if mibBuilder.loadTexts:
    ciscoPortQosStatsMIBGroupRev2Supp2.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoPortQosStatsMIBGroupRev2Supp2.setDescription("A collection of objects providing per Port QoS statistics. This object is deprecated since all the objects in this MIB file is being deprecated.")

ciscoPortQosStatsMIBGroupRev2Supp3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 3, 2, 7)
)
ciscoPortQosStatsMIBGroupRev2Supp3.setObjects(
      *(("CISCO-PORT-QOS-MIB", "cportQosVlanInProfPolicyOctets"),
        ("CISCO-PORT-QOS-MIB", "cportQosVlanOutOfProfPolicyOctets"),
        ("CISCO-PORT-QOS-MIB", "cportQosVlanViolateProfPolicyPkts"),
        ("CISCO-PORT-QOS-MIB", "cportQosVlanViolateProfPolicyOctets"))
)
if mibBuilder.loadTexts:
    ciscoPortQosStatsMIBGroupRev2Supp3.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoPortQosStatsMIBGroupRev2Supp3.setDescription("A collection of objects providing per Port QoS statistics. This object is deprecated since all the objects in this MIB file is being deprecated.")

ciscoPortQosStatsMIBGroupRev2Supp4 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 3, 2, 8)
)
ciscoPortQosStatsMIBGroupRev2Supp4.setObjects(
      *(("CISCO-PORT-QOS-MIB", "cportQosQueueEnqueuePkts"),
        ("CISCO-PORT-QOS-MIB", "cportQosQueueDropPkts"))
)
if mibBuilder.loadTexts:
    ciscoPortQosStatsMIBGroupRev2Supp4.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoPortQosStatsMIBGroupRev2Supp4.setDescription("A collection of objects providing per Port QoS statistics. This object is deprecated since all the objects in this MIB file is being deprecated.")

ciscoPortQosStatsMIBGroupRev2Supp5 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 3, 2, 9)
)
ciscoPortQosStatsMIBGroupRev2Supp5.setObjects(
      *(("CISCO-PORT-QOS-MIB", "cportQosClassName"),
        ("CISCO-PORT-QOS-MIB", "cportQosClassEnqueuePkts"),
        ("CISCO-PORT-QOS-MIB", "cportQosClassDropPkts"),
        ("CISCO-PORT-QOS-MIB", "cportQosClassDiscontinuityTime"))
)
if mibBuilder.loadTexts:
    ciscoPortQosStatsMIBGroupRev2Supp5.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoPortQosStatsMIBGroupRev2Supp5.setDescription("A collection of objects providing per Port QoS statistics. This object is deprecated since all the objects in this MIB file is being deprecated.")

ciscoPortQosStatsMIBGroupRev2Supp6 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 3, 2, 10)
)
ciscoPortQosStatsMIBGroupRev2Supp6.setObjects(
      *(("CISCO-PORT-QOS-MIB", "cportQosClassNameLevel1"),
        ("CISCO-PORT-QOS-MIB", "cportQosClassNameLevel2"),
        ("CISCO-PORT-QOS-MIB", "cportQosPoliceConformPkts"),
        ("CISCO-PORT-QOS-MIB", "cportQosPoliceConformOctets"),
        ("CISCO-PORT-QOS-MIB", "cportQosPoliceExceedPkts"),
        ("CISCO-PORT-QOS-MIB", "cportQosPoliceExceedOctets"),
        ("CISCO-PORT-QOS-MIB", "cportQosPoliceViolatePkts"),
        ("CISCO-PORT-QOS-MIB", "cportQosPoliceViolateOctets"),
        ("CISCO-PORT-QOS-MIB", "cportQosPoliceConformRate"),
        ("CISCO-PORT-QOS-MIB", "cportQosPoliceExceedRate"),
        ("CISCO-PORT-QOS-MIB", "cportQosPoliceViolateRate"),
        ("CISCO-PORT-QOS-MIB", "cportQosPoliceDiscontinuityTime"))
)
if mibBuilder.loadTexts:
    ciscoPortQosStatsMIBGroupRev2Supp6.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoPortQosStatsMIBGroupRev2Supp6.setDescription("A collection of objects providing per Port QoS statistics. This object is deprecated since all the objects in this MIB file is being deprecated.")

ciscoPortQosStatsMIBGroupRev2Supp7 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 3, 2, 11)
)
ciscoPortQosStatsMIBGroupRev2Supp7.setObjects(
      *(("CISCO-PORT-QOS-MIB", "cportQosDscpIngressPkts"),
        ("CISCO-PORT-QOS-MIB", "cportQosDscpIngressOctets"),
        ("CISCO-PORT-QOS-MIB", "cportQosDscpEgressPkts"),
        ("CISCO-PORT-QOS-MIB", "cportQosDscpEgressOctets"))
)
if mibBuilder.loadTexts:
    ciscoPortQosStatsMIBGroupRev2Supp7.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoPortQosStatsMIBGroupRev2Supp7.setDescription("A collection of objects providing per Port QoS statistics. This object is deprecated since all the objects in this MIB file is being deprecated.")

ciscoPortQosStatsMIBGroupRev2Supp8 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 3, 2, 12)
)
ciscoPortQosStatsMIBGroupRev2Supp8.setObjects(
      *(("CISCO-PORT-QOS-MIB", "cportQosCosIngressPkts"),
        ("CISCO-PORT-QOS-MIB", "cportQosCosIngressOctets"),
        ("CISCO-PORT-QOS-MIB", "cportQosCosEgressPkts"),
        ("CISCO-PORT-QOS-MIB", "cportQosCosEgressOctets"))
)
if mibBuilder.loadTexts:
    ciscoPortQosStatsMIBGroupRev2Supp8.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoPortQosStatsMIBGroupRev2Supp8.setDescription("A collection of objects providing per Port QoS statistics. This object is deprecated since all the objects in this MIB file is being deprecated.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoPortQosMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 3, 1, 1)
)
ciscoPortQosMIBCompliance.setObjects(
      *(("CISCO-PORT-QOS-MIB", "ciscoPortQosMIBGroup"),
        ("CISCO-PORT-QOS-MIB", "ciscoPortQosStatsMIBGroup"))
)
if mibBuilder.loadTexts:
    ciscoPortQosMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoPortQosMIBCompliance.setDescription("The compliance statement for entities which implement Port QoS functions on a Cisco router.")

ciscoPortQosMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 3, 1, 2)
)
ciscoPortQosMIBComplianceRev1.setObjects(
      *(("CISCO-PORT-QOS-MIB", "ciscoPortQosMIBGroup"),
        ("CISCO-PORT-QOS-MIB", "ciscoPortQosStatsMIBGroupRev1"))
)
if mibBuilder.loadTexts:
    ciscoPortQosMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoPortQosMIBComplianceRev1.setDescription("The compliance statement for entities which implement Port QoS functions on a Cisco router.")

ciscoPortQosMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 3, 1, 3)
)
ciscoPortQosMIBComplianceRev2.setObjects(
      *(("CISCO-PORT-QOS-MIB", "ciscoPortQosMIBGroup"),
        ("CISCO-PORT-QOS-MIB", "ciscoPortQosStatsMIBGroupRev2"))
)
if mibBuilder.loadTexts:
    ciscoPortQosMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoPortQosMIBComplianceRev2.setDescription("The compliance statement for entities which implement Port QoS functions on a Cisco router.")

ciscoPortQosMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 3, 1, 4)
)
ciscoPortQosMIBComplianceRev3.setObjects(
      *(("CISCO-PORT-QOS-MIB", "ciscoPortQosMIBGroup"),
        ("CISCO-PORT-QOS-MIB", "ciscoPortQosStatsMIBGroupRev2"),
        ("CISCO-PORT-QOS-MIB", "ciscoPortQosStatsMIBGroupRev2Supp1"))
)
if mibBuilder.loadTexts:
    ciscoPortQosMIBComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoPortQosMIBComplianceRev3.setDescription("The compliance statement for entities which implement Port QoS functions on a Cisco router.")

ciscoPortQosMIBComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 3, 1, 5)
)
ciscoPortQosMIBComplianceRev4.setObjects(
      *(("CISCO-PORT-QOS-MIB", "ciscoPortQosMIBGroup"),
        ("CISCO-PORT-QOS-MIB", "ciscoPortQosStatsMIBGroupRev2"),
        ("CISCO-PORT-QOS-MIB", "ciscoPortQosStatsMIBGroupRev2Supp1"),
        ("CISCO-PORT-QOS-MIB", "ciscoPortQosStatsMIBGroupRev2Supp2"))
)
if mibBuilder.loadTexts:
    ciscoPortQosMIBComplianceRev4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoPortQosMIBComplianceRev4.setDescription("The compliance statement for entities which implement Port QoS functions on a Cisco router.")

ciscoPortQosMIBComplianceRev5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 3, 1, 6)
)
ciscoPortQosMIBComplianceRev5.setObjects(
      *(("CISCO-PORT-QOS-MIB", "ciscoPortQosMIBGroup"),
        ("CISCO-PORT-QOS-MIB", "ciscoPortQosStatsMIBGroupRev2"),
        ("CISCO-PORT-QOS-MIB", "ciscoPortQosStatsMIBGroupRev2Supp1"),
        ("CISCO-PORT-QOS-MIB", "ciscoPortQosStatsMIBGroupRev2Supp2"),
        ("CISCO-PORT-QOS-MIB", "ciscoPortQosStatsMIBGroupRev2Supp3"))
)
if mibBuilder.loadTexts:
    ciscoPortQosMIBComplianceRev5.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoPortQosMIBComplianceRev5.setDescription("The compliance statement for entities which implement Port QoS functions on a Cisco router.")

ciscoPortQosMIBComplianceRev6 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 189, 3, 1, 7)
)
ciscoPortQosMIBComplianceRev6.setObjects(
      *(("CISCO-PORT-QOS-MIB", "ciscoPortQosMIBGroup"),
        ("CISCO-PORT-QOS-MIB", "ciscoPortQosStatsMIBGroupRev2"),
        ("CISCO-PORT-QOS-MIB", "ciscoPortQosStatsMIBGroupRev2Supp1"),
        ("CISCO-PORT-QOS-MIB", "ciscoPortQosStatsMIBGroupRev2Supp2"),
        ("CISCO-PORT-QOS-MIB", "ciscoPortQosStatsMIBGroupRev2Supp3"),
        ("CISCO-PORT-QOS-MIB", "ciscoPortQosStatsMIBGroupRev2Supp4"),
        ("CISCO-PORT-QOS-MIB", "ciscoPortQosStatsMIBGroupRev2Supp5"),
        ("CISCO-PORT-QOS-MIB", "ciscoPortQosStatsMIBGroupRev2Supp6"),
        ("CISCO-PORT-QOS-MIB", "ciscoPortQosStatsMIBGroupRev2Supp7"),
        ("CISCO-PORT-QOS-MIB", "ciscoPortQosStatsMIBGroupRev2Supp8"))
)
if mibBuilder.loadTexts:
    ciscoPortQosMIBComplianceRev6.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoPortQosMIBComplianceRev6.setDescription("The compliance statement for entities which implement Port QoS functions on a Cisco router.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-PORT-QOS-MIB",
    **{"ciscoPortQosMIB": ciscoPortQosMIB,
       "ciscoPortQosMIBObjects": ciscoPortQosMIBObjects,
       "cportQosRLConfig": cportQosRLConfig,
       "cportQosRLConfigTable": cportQosRLConfigTable,
       "cportQosRLConfigEntry": cportQosRLConfigEntry,
       "cportQosRLConfigDirection": cportQosRLConfigDirection,
       "cportQosRLConfigEnable": cportQosRLConfigEnable,
       "cportQosRLConfigRate": cportQosRLConfigRate,
       "cportQosRLConfigBurstSize": cportQosRLConfigBurstSize,
       "cportQosTSConfig": cportQosTSConfig,
       "cportQosTSConfigTable": cportQosTSConfigTable,
       "cportQosTSConfigEntry": cportQosTSConfigEntry,
       "cportQosTSConfigEnable": cportQosTSConfigEnable,
       "cportQosTSConfigRate": cportQosTSConfigRate,
       "cportQosTSConfigBurstSize": cportQosTSConfigBurstSize,
       "cportQosStatistics": cportQosStatistics,
       "cportQosIndexType": cportQosIndexType,
       "cportQosStatsTable": cportQosStatsTable,
       "cportQosStatsEntry": cportQosStatsEntry,
       "cportQosDirection": cportQosDirection,
       "cportQosIndex": cportQosIndex,
       "cportQosPrePolicyPkts": cportQosPrePolicyPkts,
       "cportQosPrePolicyOctets": cportQosPrePolicyOctets,
       "cportQosPostPolicyPkts": cportQosPostPolicyPkts,
       "cportQosPostPolicyOctets": cportQosPostPolicyOctets,
       "cportQosDropPkts": cportQosDropPkts,
       "cportQosDropOctets": cportQosDropOctets,
       "cportQosClassifiedOctets": cportQosClassifiedOctets,
       "cportQosClassifiedPkts": cportQosClassifiedPkts,
       "cportQosNoChangePkts": cportQosNoChangePkts,
       "cportQosNoChangeOctets": cportQosNoChangeOctets,
       "cportQosInProfPolicyPkts": cportQosInProfPolicyPkts,
       "cportQosOutOfProfPolicyPkts": cportQosOutOfProfPolicyPkts,
       "cportQosInProfPolicyOctets": cportQosInProfPolicyOctets,
       "cportQosOutOfProfPolicyOctets": cportQosOutOfProfPolicyOctets,
       "cportQosViolateProfPolicyPkts": cportQosViolateProfPolicyPkts,
       "cportQosViolateProfPolicyOctets": cportQosViolateProfPolicyOctets,
       "cportQosIndexTypeNew": cportQosIndexTypeNew,
       "cportQosInVlanStatsTable": cportQosInVlanStatsTable,
       "cportQosInVlanStatsEntry": cportQosInVlanStatsEntry,
       "cportQosVlanInProfPolicyPkts": cportQosVlanInProfPolicyPkts,
       "cportQosVlanOutOfProfPolicyPkts": cportQosVlanOutOfProfPolicyPkts,
       "cportQosVlanInProfPolicyOctets": cportQosVlanInProfPolicyOctets,
       "cportQosVlanOutOfProfPolicyOctets": cportQosVlanOutOfProfPolicyOctets,
       "cportQosVlanViolateProfPolicyPkts": cportQosVlanViolateProfPolicyPkts,
       "cportQosVlanViolateProfPolicyOctets": cportQosVlanViolateProfPolicyOctets,
       "cportQosEgressQueueStatsTable": cportQosEgressQueueStatsTable,
       "cportQosEgressQueueStatsEntry": cportQosEgressQueueStatsEntry,
       "cportQosQueueId": cportQosQueueId,
       "cportQosQueueThreshold": cportQosQueueThreshold,
       "cportQosQueueEnqueuePkts": cportQosQueueEnqueuePkts,
       "cportQosQueueDropPkts": cportQosQueueDropPkts,
       "cportQosClassEgressStatsTable": cportQosClassEgressStatsTable,
       "cportQosClassEgressStatsEntry": cportQosClassEgressStatsEntry,
       "cportQosClassId": cportQosClassId,
       "cportQosClassThreshold": cportQosClassThreshold,
       "cportQosClassName": cportQosClassName,
       "cportQosClassEnqueuePkts": cportQosClassEnqueuePkts,
       "cportQosClassDropPkts": cportQosClassDropPkts,
       "cportQosClassDiscontinuityTime": cportQosClassDiscontinuityTime,
       "cportQosClassIngressStatsTable": cportQosClassIngressStatsTable,
       "cportQosClassIngressStatsEntry": cportQosClassIngressStatsEntry,
       "cportQosClassIdLevel1": cportQosClassIdLevel1,
       "cportQosClassIdLevel2": cportQosClassIdLevel2,
       "cportQosClassNameLevel1": cportQosClassNameLevel1,
       "cportQosClassNameLevel2": cportQosClassNameLevel2,
       "cportQosPoliceConformPkts": cportQosPoliceConformPkts,
       "cportQosPoliceConformOctets": cportQosPoliceConformOctets,
       "cportQosPoliceExceedPkts": cportQosPoliceExceedPkts,
       "cportQosPoliceExceedOctets": cportQosPoliceExceedOctets,
       "cportQosPoliceViolatePkts": cportQosPoliceViolatePkts,
       "cportQosPoliceViolateOctets": cportQosPoliceViolateOctets,
       "cportQosPoliceConformRate": cportQosPoliceConformRate,
       "cportQosPoliceExceedRate": cportQosPoliceExceedRate,
       "cportQosPoliceViolateRate": cportQosPoliceViolateRate,
       "cportQosPoliceDiscontinuityTime": cportQosPoliceDiscontinuityTime,
       "cportQosDscpStatsTable": cportQosDscpStatsTable,
       "cportQosDscpStatsEntry": cportQosDscpStatsEntry,
       "cportQosDscpValue": cportQosDscpValue,
       "cportQosDscpIngressPkts": cportQosDscpIngressPkts,
       "cportQosDscpIngressOctets": cportQosDscpIngressOctets,
       "cportQosDscpEgressPkts": cportQosDscpEgressPkts,
       "cportQosDscpEgressOctets": cportQosDscpEgressOctets,
       "cportQosCosStatsTable": cportQosCosStatsTable,
       "cportQosCosStatsEntry": cportQosCosStatsEntry,
       "cportQosCosValue": cportQosCosValue,
       "cportQosCosIngressPkts": cportQosCosIngressPkts,
       "cportQosCosIngressOctets": cportQosCosIngressOctets,
       "cportQosCosEgressPkts": cportQosCosEgressPkts,
       "cportQosCosEgressOctets": cportQosCosEgressOctets,
       "ciscoPortQosMIBNotifications": ciscoPortQosMIBNotifications,
       "ciscoPortQosMIBConformance": ciscoPortQosMIBConformance,
       "ciscoPortQosMIBCompliances": ciscoPortQosMIBCompliances,
       "ciscoPortQosMIBCompliance": ciscoPortQosMIBCompliance,
       "ciscoPortQosMIBComplianceRev1": ciscoPortQosMIBComplianceRev1,
       "ciscoPortQosMIBComplianceRev2": ciscoPortQosMIBComplianceRev2,
       "ciscoPortQosMIBComplianceRev3": ciscoPortQosMIBComplianceRev3,
       "ciscoPortQosMIBComplianceRev4": ciscoPortQosMIBComplianceRev4,
       "ciscoPortQosMIBComplianceRev5": ciscoPortQosMIBComplianceRev5,
       "ciscoPortQosMIBComplianceRev6": ciscoPortQosMIBComplianceRev6,
       "ciscoPortQosMIBGroups": ciscoPortQosMIBGroups,
       "ciscoPortQosMIBGroup": ciscoPortQosMIBGroup,
       "ciscoPortQosStatsMIBGroup": ciscoPortQosStatsMIBGroup,
       "ciscoPortQosStatsMIBGroupRev1": ciscoPortQosStatsMIBGroupRev1,
       "ciscoPortQosStatsMIBGroupRev2": ciscoPortQosStatsMIBGroupRev2,
       "ciscoPortQosStatsMIBGroupRev2Supp1": ciscoPortQosStatsMIBGroupRev2Supp1,
       "ciscoPortQosStatsMIBGroupRev2Supp2": ciscoPortQosStatsMIBGroupRev2Supp2,
       "ciscoPortQosStatsMIBGroupRev2Supp3": ciscoPortQosStatsMIBGroupRev2Supp3,
       "ciscoPortQosStatsMIBGroupRev2Supp4": ciscoPortQosStatsMIBGroupRev2Supp4,
       "ciscoPortQosStatsMIBGroupRev2Supp5": ciscoPortQosStatsMIBGroupRev2Supp5,
       "ciscoPortQosStatsMIBGroupRev2Supp6": ciscoPortQosStatsMIBGroupRev2Supp6,
       "ciscoPortQosStatsMIBGroupRev2Supp7": ciscoPortQosStatsMIBGroupRev2Supp7,
       "ciscoPortQosStatsMIBGroupRev2Supp8": ciscoPortQosStatsMIBGroupRev2Supp8}
)
