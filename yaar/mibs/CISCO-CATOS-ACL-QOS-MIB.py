# SNMP MIB module (CISCO-CATOS-ACL-QOS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CATOS-ACL-QOS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:08:59 2026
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
 Percent,
 QosInterfaceQueueType,
 QosLayer2Cos) = mibBuilder.importSymbols(
    "CISCO-QOS-PIB-MIB",
    "Dscp",
    "Percent",
    "QosInterfaceQueueType",
    "QosLayer2Cos")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(cseFlowDataEntry,) = mibBuilder.importSymbols(
    "CISCO-SWITCH-ENGINE-MIB",
    "cseFlowDataEntry")

(CiscoIpProtocol,
 CiscoPortList) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoIpProtocol",
    "CiscoPortList")

(VlanIndex,) = mibBuilder.importSymbols(
    "CISCO-VTP-MIB",
    "VlanIndex")

(CounterBasedGauge64,) = mibBuilder.importSymbols(
    "HCNUM-TC",
    "CounterBasedGauge64")

(InterfaceIndex,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "ifIndex")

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
 MacAddress,
 PhysAddress,
 RowStatus,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoCatOSAclQosMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 179)
)
if mibBuilder.loadTexts:
    ciscoCatOSAclQosMIB.setRevisions(
        ("2007-11-02 00:00",
         "2006-07-15 00:00",
         "2005-07-26 00:00",
         "2004-05-26 00:00",
         "2003-11-26 00:00",
         "2003-10-28 00:00",
         "2003-09-30 00:00",
         "2003-07-01 00:00",
         "2003-03-05 00:00",
         "2002-10-10 00:00",
         "2002-01-17 00:00",
         "2001-10-18 00:00",
         "2001-02-15 00:00",
         "2001-02-07 00:00")
    )
if mibBuilder.loadTexts:
    ciscoCatOSAclQosMIB.setLastUpdated("200711020000Z")
if mibBuilder.loadTexts:
    ciscoCatOSAclQosMIB.setOrganization("Cisco Systems Inc. ")
if mibBuilder.loadTexts:
    ciscoCatOSAclQosMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wbu@cisco.com")
if mibBuilder.loadTexts:
    ciscoCatOSAclQosMIB.setDescription("This MIB module is for Access Control Lists(ACLs) configuration of Quality of Service (QoS) as well as Security feature on the Cisco Catalyst 5000/6000 series switch running CatOS. It also provides QoS configuration and statistics information. Configuration information available through this MIB includes Security and QoS ACL configuration for IP, IPX and Layer 2 traffic, QoS and Security configuration parameters. Statistics available through this MIB includes QoS statistics for Layer 3 traffic. In addition, detailed, flow-specific statistics are also available. This MIB module is applied in conjunction with CISCO-QOS-POLICY-CONFIG-MIB. The configuration information available through this MIB takes effect throughout the device when the value of qosPrOperPolicySource object in CISCO-QOS-POLICY-CONFIG-MIB is 'local' or applies to a specific interface when the value of qosPrIfOperPolicySource object in CISCO-QOS-POLICY-CONFIG-MIB which associates with that interface is 'local' while the value of qosPrOperPolicySource is not 'local'. The following terms are used throughout this MIB: ACE stands for Access Control Entry. An ACL consists of an ordered set of ACEs. ACE is a filter which is used to identify flows with certain characteristics. It includes fields such as ingress/egress ports, L2(layer 2) addresses, L3(layer 3) addresses, TCP/UDP port numbers, etc. QoS ACE and Security ACE are very similar to each other but the actions of the ACEs are different. Security ACEs are compared to each packet, and each ACE specifies whether packets that match with it are either forwarded or dropped. ESP: Enscrypted Security Payload. QoS is the method which attempts to ensure that the network requirements of different applications can be met by giving preferential forwarding treatment to some traffic. It is usually consisted of these steps: classification, policing, output scheduling, marking and shaping. Classification identifies the traffic. Policing checks if the traffic conformed to a specified criteria. Output scheduling, marking and shaping control how the traffic is transmitted to the next hop. A flow is a non-specific term for a microflow or an aggregate flow. Microflow is a single instance of an application to application flow of packets which is identified by source address, source port, destination address, destination port and protocol id. Aggregate flow is a collection of microflows that are treated together as one for the purpose of QoS. DSCP (Differentiated Services Code Point) is the six most significant bits of the ToS field in a IP packet header. DSCP Mutation: the previous hop(s) and the following hop(s) of a device may reside in a different QoS domain. A QoS domain refers to the set of QoS rules and conventions adopted by an administrative entity. For instance, a set of DSCP values may have a different meaning in different domains. DSCP mutation allows a DSCP set to be mutated or transformed in order to maintain semantic compatibility between adjacent domains. The mutation is done via mapping tables which maps the old DSCP value from one domain to a new DSCP value in the other domain. IP precedence is the three most significant bits of the ToS field in a IP packet header. Cos (Class of Service) is the three bits in the layer 2 header that indicates user priority value assigned to this packet. Trust state is a parameter configured at a physical interface or an ACL to determine a DSCP value assigned to a packet for QoS purpose. In profile packet is a packet that does not cause the committed access rate of the packet's flow to be exceeded. Out of profile packet is a packet that cause the committed access rate of the packet's flow to be exceeded. To accomplish classification, the user defines an ACL describing the specification of a traffic flow then attaches this ACL to a physical interface or a vlan. When a packet arrives at an interface, depending on the configured trust state at that interface, it can either be matched against an ACL if the trust state is not trusted or get a DSCP assigned and go directly to output scheduling. In the former case, when the packet matches an ACE in the attached ACL, the next step will be policing. At the end of classification process, a packet has a DSCP value assigned. In some platform (e.g. Catalyst 4000) that does not support ACL configuration, classification is accomplished by matching the Cos value of incoming packet. A packet can be policed at microflow or aggregate flow level. Policing is done using the token bucket algorithm. At the end of policing process, if packet does not cause the flow to exceed the normal rate, it will continue to the next step. Otherwise, the packet is dropped or assigned a 'policed' DSCP value. Some platforms support multi-rate policing. When packet causes the flow to exceed the normal rate but not the excess rate, it is assigned a 'policed' DSCP value. When packet causes the flow to exceed excess rate, it is either dropped or has a 'policed' DSCP value assigned. After policing process, the next step is output scheduling. Output scheduling is the process of assigning a packet to a queue and a threshold according to the packet's Cos value. To get its Cos value, a DSCP to Cos mapping will be performed. This MIB also defines 'Security ACLs' which some devices support as a mean to enforce security. Security ACLs, attached at an ingress interface, are compared to each packet arriving at that interface. If the packet matches an ACE in the ACLs, it is either permitted to go through the device or blocked and dropped or redirected to another interface.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CaqAclName(TextualConvention, OctetString):
    status = "current"
    displayHint = "31a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 31),
    )

    if mibBuilder.loadTexts:
        description = "A character string for an ACL (Access Control List) name. Valid characters are a-z, A-Z, 0-9, '-', '_' and '.'. Some devices may require that an AclName contains at least one non-numeric character. Acl name is case sensitive."


class CaqPolicerName(TextualConvention, OctetString):
    status = "current"
    displayHint = "31a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 31),
    )

    if mibBuilder.loadTexts:
        description = "A character string for a policer name. Valid characters are a-z, A-Z, 0-9, '-', '_' and '.'. Some devices may require that a PolicerName contains at least one non-numeric character. Policer name is case sensitive."


class CaqPolicerNameOrEmpty(TextualConvention, OctetString):
    status = "current"
    displayHint = "31a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 31),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention is an extension of the PolicerName convention. The latter defines a non-empty policer name. This extension permits the additional value of empty string. Examples of the usage of empty string might include situations where there is no policer defined for an ACE."


class CaqAdjacencyName(TextualConvention, OctetString):
    status = "current"
    displayHint = "18a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 18),
    )

    if mibBuilder.loadTexts:
        description = "A character string for an adjacency name. Valid characters are a-z, A-Z, 0-9, '-', '_' and '.'. Some devices may require that an AdjacencyName contains at least one non-numeric character. Adjacency name is case sensitive."


class CaqDirection(TextualConvention, Integer32):
    status = "current"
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

    if mibBuilder.loadTexts:
        description = "Indicates a particular direction of traffic."


class CaqIpPrecedence(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )

    if mibBuilder.loadTexts:
        description = "Indicates the IP precedence."
    if mibBuilder.loadTexts:
        reference = "RFC791 INTERNET PROTOCOL, Chapter 3.1"


class CaqQueueNumber(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )

    if mibBuilder.loadTexts:
        description = "An integer indicates a queue number."


class CaqThresholdNumber(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )

    if mibBuilder.loadTexts:
        description = "An integer indicates a threshold number."


class CaqHitCountAclType(TextualConvention, Integer32):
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
        *(("ipSecurity", 1),
          ("ipxSecurity", 2),
          ("macSecurity", 3))
    )

    if mibBuilder.loadTexts:
        description = "An integer indicating the ACL type that supports ACL hit count feature."


# MIB Managed Objects in the order of their OIDs

_CiscoCatOSAclQosMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCatOSAclQosMIBObjects = _CiscoCatOSAclQosMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1)
)
_CaqGlobalObjects_ObjectIdentity = ObjectIdentity
caqGlobalObjects = _CaqGlobalObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1)
)
_CaqCosToDscpTable_Object = MibTable
caqCosToDscpTable = _CaqCosToDscpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 1)
)
if mibBuilder.loadTexts:
    caqCosToDscpTable.setStatus("current")
if mibBuilder.loadTexts:
    caqCosToDscpTable.setDescription("This table contains the mapping of Cos values to DSCP values. This map is used to associate the Cos of packets arriving at a port to a DSCP where the port's trust state is trustCoS(2). This map is a table of eight Cos values (0 through 7) and their corresponding DSCP values. This mapping applies to every port on the device.")
_CaqCosToDscpEntry_Object = MibTableRow
caqCosToDscpEntry = _CaqCosToDscpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 1, 1)
)
caqCosToDscpEntry.setIndexNames(
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqCosToDscpCos"),
)
if mibBuilder.loadTexts:
    caqCosToDscpEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqCosToDscpEntry.setDescription("Each row contains the mapping from a CoS value to a DSCP value.")
_CaqCosToDscpCos_Type = QosLayer2Cos
_CaqCosToDscpCos_Object = MibTableColumn
caqCosToDscpCos = _CaqCosToDscpCos_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 1, 1, 1),
    _CaqCosToDscpCos_Type()
)
caqCosToDscpCos.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqCosToDscpCos.setStatus("current")
if mibBuilder.loadTexts:
    caqCosToDscpCos.setDescription("The CoS value being mapped to the DSCP value in this device.")
_CaqCosToDscpDscp_Type = Dscp
_CaqCosToDscpDscp_Object = MibTableColumn
caqCosToDscpDscp = _CaqCosToDscpDscp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 1, 1, 2),
    _CaqCosToDscpDscp_Type()
)
caqCosToDscpDscp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqCosToDscpDscp.setStatus("current")
if mibBuilder.loadTexts:
    caqCosToDscpDscp.setDescription("The DSCP value which the CoS value maps to. The default configuration is : CoS DSCP 0 0 1 8 2 16 3 24 4 32 5 40 6 48 7 56 .")
_CaqIpPrecToDscpTable_Object = MibTable
caqIpPrecToDscpTable = _CaqIpPrecToDscpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 2)
)
if mibBuilder.loadTexts:
    caqIpPrecToDscpTable.setStatus("current")
if mibBuilder.loadTexts:
    caqIpPrecToDscpTable.setDescription("This table contains the mapping of IP Precedence to DSCP. This map is used to associate the IP Precedence of IP packets arriving at a port to a DSCP where the port's trust state is trustIpPrec(3). This map is a table of eight IpPrecedence values (0 through 7) and their corresponding DSCP values. This mapping applies to every port on the device.")
_CaqIpPrecToDscpEntry_Object = MibTableRow
caqIpPrecToDscpEntry = _CaqIpPrecToDscpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 2, 1)
)
caqIpPrecToDscpEntry.setIndexNames(
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqIpPrecToDscpIpPrec"),
)
if mibBuilder.loadTexts:
    caqIpPrecToDscpEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqIpPrecToDscpEntry.setDescription("Each row contains the mapping from an IP Precedence value to a DSCP value.")
_CaqIpPrecToDscpIpPrec_Type = CaqIpPrecedence
_CaqIpPrecToDscpIpPrec_Object = MibTableColumn
caqIpPrecToDscpIpPrec = _CaqIpPrecToDscpIpPrec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 2, 1, 1),
    _CaqIpPrecToDscpIpPrec_Type()
)
caqIpPrecToDscpIpPrec.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqIpPrecToDscpIpPrec.setStatus("current")
if mibBuilder.loadTexts:
    caqIpPrecToDscpIpPrec.setDescription("The IP Precedence value being mapped to the DSCP value in this device.")
_CaqIpPrecToDscpDscp_Type = Dscp
_CaqIpPrecToDscpDscp_Object = MibTableColumn
caqIpPrecToDscpDscp = _CaqIpPrecToDscpDscp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 2, 1, 2),
    _CaqIpPrecToDscpDscp_Type()
)
caqIpPrecToDscpDscp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqIpPrecToDscpDscp.setStatus("current")
if mibBuilder.loadTexts:
    caqIpPrecToDscpDscp.setDescription("The DSCP value which the IP Precedence value maps to. The default configuration is the identity function : IPPrec DSCP 0 0 1 8 2 16 3 24 4 32 5 40 6 48 7 56 .")
_CaqDscpMappingTable_Object = MibTable
caqDscpMappingTable = _CaqDscpMappingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 3)
)
if mibBuilder.loadTexts:
    caqDscpMappingTable.setStatus("current")
if mibBuilder.loadTexts:
    caqDscpMappingTable.setDescription("This table always has 64 entries, one for each DSCP value. The table contains three mappings from the DSCP value assigned to a packet. One mapping is to the egress CoS to be stored in the layer-2 frame headers for output on 802.1Q or ISL interfaces. The other two mappings are to the remarked (or 'marked down') DSCP values which are used when a policer's requires that a packet's DSCP value to be modified. Of these two mappings, one is for a Normal Rate policer, and the other is for an Excess Rate policer. These mappings apply for every port on the device.")
_CaqDscpMappingEntry_Object = MibTableRow
caqDscpMappingEntry = _CaqDscpMappingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 3, 1)
)
caqDscpMappingEntry.setIndexNames(
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqDscpMappingDscp"),
)
if mibBuilder.loadTexts:
    caqDscpMappingEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqDscpMappingEntry.setDescription("Each row contains the mapping from DSCP value to CoS value and policed DSCP.")
_CaqDscpMappingDscp_Type = Dscp
_CaqDscpMappingDscp_Object = MibTableColumn
caqDscpMappingDscp = _CaqDscpMappingDscp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 3, 1, 1),
    _CaqDscpMappingDscp_Type()
)
caqDscpMappingDscp.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqDscpMappingDscp.setStatus("current")
if mibBuilder.loadTexts:
    caqDscpMappingDscp.setDescription("The DSCP value being mapped to the CoS value and policed DSCP value in this device.")
_CaqDscpMappingCos_Type = QosLayer2Cos
_CaqDscpMappingCos_Object = MibTableColumn
caqDscpMappingCos = _CaqDscpMappingCos_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 3, 1, 2),
    _CaqDscpMappingCos_Type()
)
caqDscpMappingCos.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqDscpMappingCos.setStatus("current")
if mibBuilder.loadTexts:
    caqDscpMappingCos.setDescription("The CoS value which the DSCP values maps to. The default configuration is calculated from the formula CoS = DSCP divide by 8. That is: DSCP 0-7 all map to CoS 0; DSCP 8-15 all map to CoS 1; ... DSCP 32-39 all map to CoS 4; ... DSCP 56-63 all map to CoS 7.")
_CaqDscpMappingNRPolicedDscp_Type = Dscp
_CaqDscpMappingNRPolicedDscp_Object = MibTableColumn
caqDscpMappingNRPolicedDscp = _CaqDscpMappingNRPolicedDscp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 3, 1, 3),
    _CaqDscpMappingNRPolicedDscp_Type()
)
caqDscpMappingNRPolicedDscp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqDscpMappingNRPolicedDscp.setStatus("current")
if mibBuilder.loadTexts:
    caqDscpMappingNRPolicedDscp.setDescription("The normal rate policed DSCP value which the DSCP values maps to. The normal rate default mapping of DSCP to 'marked down' DSCP is the identity function. That is: 63 -> 63 62 -> 62 ... 31 -> 31 ... 2 -> 2 1 -> 1 0 -> 0.")
_CaqDscpMappingERPolicedDscp_Type = Dscp
_CaqDscpMappingERPolicedDscp_Object = MibTableColumn
caqDscpMappingERPolicedDscp = _CaqDscpMappingERPolicedDscp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 3, 1, 4),
    _CaqDscpMappingERPolicedDscp_Type()
)
caqDscpMappingERPolicedDscp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqDscpMappingERPolicedDscp.setStatus("current")
if mibBuilder.loadTexts:
    caqDscpMappingERPolicedDscp.setDescription("The excess rate policed DSCP value which the DSCP values maps to. If the value of caqFlowPolicerExcessRateSupport object is false(2), this object cannot be instantiated. The excess rate default DSCP mapping of DSCP to 'marked down' DSCP is the identity function. That is: 63 -> 63 62 -> 62 ... 31 -> 31 ... 2 -> 2 1 -> 1 0 -> 0.")
_CaqCosAssignmentTable_Object = MibTable
caqCosAssignmentTable = _CaqCosAssignmentTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 4)
)
if mibBuilder.loadTexts:
    caqCosAssignmentTable.setStatus("current")
if mibBuilder.loadTexts:
    caqCosAssignmentTable.setDescription("This table provides the information for and configuration of assigning packets to queues and thresholds based on their CoS value.")
_CaqCosAssignmentEntry_Object = MibTableRow
caqCosAssignmentEntry = _CaqCosAssignmentEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 4, 1)
)
caqCosAssignmentEntry.setIndexNames(
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqCosAssignQueueType"),
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqCosAssignCos"),
)
if mibBuilder.loadTexts:
    caqCosAssignmentEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqCosAssignmentEntry.setDescription("The assignment of packets to a pair of queue and threshold based on their Cos value. The packets assignment also depends on port types. For each port type, there is a set of Cos value (0..7) associated with a pair of queue number and threshold number (q,t). Packets that have their Cos value belong to a particular set will be assigned to the pair of queue number and threshold number that this set associated with.")
_CaqCosAssignQueueType_Type = QosInterfaceQueueType
_CaqCosAssignQueueType_Object = MibTableColumn
caqCosAssignQueueType = _CaqCosAssignQueueType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 4, 1, 1),
    _CaqCosAssignQueueType_Type()
)
caqCosAssignQueueType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqCosAssignQueueType.setStatus("current")
if mibBuilder.loadTexts:
    caqCosAssignQueueType.setDescription("The queue type of this interface.")
_CaqCosAssignCos_Type = QosLayer2Cos
_CaqCosAssignCos_Object = MibTableColumn
caqCosAssignCos = _CaqCosAssignCos_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 4, 1, 2),
    _CaqCosAssignCos_Type()
)
caqCosAssignCos.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqCosAssignCos.setStatus("current")
if mibBuilder.loadTexts:
    caqCosAssignCos.setDescription("Indicates the Cos value which is used to match the Cos value of packets for queue assignment.")
_CaqCosAssignQueueNumber_Type = CaqQueueNumber
_CaqCosAssignQueueNumber_Object = MibTableColumn
caqCosAssignQueueNumber = _CaqCosAssignQueueNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 4, 1, 3),
    _CaqCosAssignQueueNumber_Type()
)
caqCosAssignQueueNumber.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqCosAssignQueueNumber.setStatus("current")
if mibBuilder.loadTexts:
    caqCosAssignQueueNumber.setDescription("The queue number which the Cos value denoted by caqCosAssignCos will be associated with. This queue number must not larger than the queue count defined by caqCosAssignQueueType.")
_CaqCosAssignThresholdNumber_Type = CaqThresholdNumber
_CaqCosAssignThresholdNumber_Object = MibTableColumn
caqCosAssignThresholdNumber = _CaqCosAssignThresholdNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 4, 1, 4),
    _CaqCosAssignThresholdNumber_Type()
)
caqCosAssignThresholdNumber.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqCosAssignThresholdNumber.setStatus("current")
if mibBuilder.loadTexts:
    caqCosAssignThresholdNumber.setDescription("The threshold number which the Cos value denoted by caqCosAssignCos will be associated with. This threshold number must not larger than the threshold count defined by caqCosAssignQueueType.")
_CaqQueueThresholdTable_Object = MibTable
caqQueueThresholdTable = _CaqQueueThresholdTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 5)
)
if mibBuilder.loadTexts:
    caqQueueThresholdTable.setStatus("current")
if mibBuilder.loadTexts:
    caqQueueThresholdTable.setDescription("This table maintains threshold parameters for the specified queue number and threshold number of a port type.")
_CaqQueueThresholdEntry_Object = MibTableRow
caqQueueThresholdEntry = _CaqQueueThresholdEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 5, 1)
)
caqQueueThresholdEntry.setIndexNames(
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqQueueThreshQueueType"),
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqQueueThreshQueueIndex"),
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqQueueThreshThresholdIndex"),
)
if mibBuilder.loadTexts:
    caqQueueThresholdEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqQueueThresholdEntry.setDescription("For each threshold of a queue, there are parameters to set on the threshold. This entry contains the parameters.")
_CaqQueueThreshQueueType_Type = QosInterfaceQueueType
_CaqQueueThreshQueueType_Object = MibTableColumn
caqQueueThreshQueueType = _CaqQueueThreshQueueType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 5, 1, 1),
    _CaqQueueThreshQueueType_Type()
)
caqQueueThreshQueueType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqQueueThreshQueueType.setStatus("current")
if mibBuilder.loadTexts:
    caqQueueThreshQueueType.setDescription("Indicates the queue type.")
_CaqQueueThreshQueueIndex_Type = CaqQueueNumber
_CaqQueueThreshQueueIndex_Object = MibTableColumn
caqQueueThreshQueueIndex = _CaqQueueThreshQueueIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 5, 1, 2),
    _CaqQueueThreshQueueIndex_Type()
)
caqQueueThreshQueueIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqQueueThreshQueueIndex.setStatus("current")
if mibBuilder.loadTexts:
    caqQueueThreshQueueIndex.setDescription("Indicates queue number. This queue number must not be larger than the queue count defined by caqQueueThreshQueueType.")
_CaqQueueThreshThresholdIndex_Type = CaqThresholdNumber
_CaqQueueThreshThresholdIndex_Object = MibTableColumn
caqQueueThreshThresholdIndex = _CaqQueueThreshThresholdIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 5, 1, 3),
    _CaqQueueThreshThresholdIndex_Type()
)
caqQueueThreshThresholdIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqQueueThreshThresholdIndex.setStatus("current")
if mibBuilder.loadTexts:
    caqQueueThreshThresholdIndex.setDescription("Indicates threshold number. This threshold number must not be larger than the threshold count defined by caqQueueThreshQueueType.")


class _CaqQueueThreshDropAlgorithm_Type(Integer32):
    """Custom type caqQueueThreshDropAlgorithm based on Integer32"""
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


_CaqQueueThreshDropAlgorithm_Type.__name__ = "Integer32"
_CaqQueueThreshDropAlgorithm_Object = MibTableColumn
caqQueueThreshDropAlgorithm = _CaqQueueThreshDropAlgorithm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 5, 1, 4),
    _CaqQueueThreshDropAlgorithm_Type()
)
caqQueueThreshDropAlgorithm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqQueueThreshDropAlgorithm.setStatus("current")
if mibBuilder.loadTexts:
    caqQueueThreshDropAlgorithm.setDescription("Indicates the drop algorithm used at this queue and threshold. tailDrop(1) indicates that tailDrop is used. wred(2) indicates that WRED is used.")


class _CaqQueueThreshDropThreshold_Type(Unsigned32):
    """Custom type caqQueueThreshDropThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CaqQueueThreshDropThreshold_Type.__name__ = "Unsigned32"
_CaqQueueThreshDropThreshold_Object = MibTableColumn
caqQueueThreshDropThreshold = _CaqQueueThreshDropThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 5, 1, 5),
    _CaqQueueThreshDropThreshold_Type()
)
caqQueueThreshDropThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqQueueThreshDropThreshold.setStatus("current")
if mibBuilder.loadTexts:
    caqQueueThreshDropThreshold.setUnits("percent")
if mibBuilder.loadTexts:
    caqQueueThreshDropThreshold.setDescription("This object specifies the drop threshold parameter for a pair of queue and threshold of an interface queue type when the drop algorithm is tail drop. Once the packets in the buffer is more than the value of this object, the incoming packets of the buffer are dropped. The value is a percentage of the full buffer. This object is instantiated only if the value of caqQueueThreshDropAlgorithm is tailDrop(1).")
_CaqQueueThreshMinWredThreshold_Type = Percent
_CaqQueueThreshMinWredThreshold_Object = MibTableColumn
caqQueueThreshMinWredThreshold = _CaqQueueThreshMinWredThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 5, 1, 6),
    _CaqQueueThreshMinWredThreshold_Type()
)
caqQueueThreshMinWredThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqQueueThreshMinWredThreshold.setStatus("current")
if mibBuilder.loadTexts:
    caqQueueThreshMinWredThreshold.setDescription("This object specifies the min WRED threshold parameter of a threshold number for the specific port type when WRED drop algorithm is used. WRED (Weighted Random Early Detect) is a mechanism which drops packets fairly during congestion so that adaptive applications can react to congestion. This object specifies a percentage of the buffer size. This object is instantiated only if the value of caqQueueThreshDropAlgorithm is wred(2).")


class _CaqQueueThreshMaxWredThreshold_Type(Unsigned32):
    """Custom type caqQueueThreshMaxWredThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CaqQueueThreshMaxWredThreshold_Type.__name__ = "Unsigned32"
_CaqQueueThreshMaxWredThreshold_Object = MibTableColumn
caqQueueThreshMaxWredThreshold = _CaqQueueThreshMaxWredThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 5, 1, 7),
    _CaqQueueThreshMaxWredThreshold_Type()
)
caqQueueThreshMaxWredThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqQueueThreshMaxWredThreshold.setStatus("current")
if mibBuilder.loadTexts:
    caqQueueThreshMaxWredThreshold.setUnits("percent")
if mibBuilder.loadTexts:
    caqQueueThreshMaxWredThreshold.setDescription("This object specifies the max WRED threshold parameter of a threshold number for the specific port type when WRED drop algorithm is used. This object is instantiated only if the value of caqQueueThreshDropAlgorithm is wred(2).")
_CaqQueueTable_Object = MibTable
caqQueueTable = _CaqQueueTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 6)
)
if mibBuilder.loadTexts:
    caqQueueTable.setStatus("current")
if mibBuilder.loadTexts:
    caqQueueTable.setDescription("A table used to configure the WRR (weighted round robin) weights for queues and the ratio of memory buffer allocation for each queue. It only contains entries for the specific port types which supports either WRR or buffer allocation.")
_CaqQueueEntry_Object = MibTableRow
caqQueueEntry = _CaqQueueEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 6, 1)
)
caqQueueEntry.setIndexNames(
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqQueueDirection"),
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqQueueType"),
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqQueueNumber"),
)
if mibBuilder.loadTexts:
    caqQueueEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqQueueEntry.setDescription("A set of WRR weight and memory buffer allocation ratio for ingress or egress of a specific queue.")
_CaqQueueDirection_Type = CaqDirection
_CaqQueueDirection_Object = MibTableColumn
caqQueueDirection = _CaqQueueDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 6, 1, 1),
    _CaqQueueDirection_Type()
)
caqQueueDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqQueueDirection.setStatus("current")
if mibBuilder.loadTexts:
    caqQueueDirection.setDescription("Indicates whether this row's queue parameters are to be applied for ingress or for egress traffic.")
_CaqQueueType_Type = QosInterfaceQueueType
_CaqQueueType_Object = MibTableColumn
caqQueueType = _CaqQueueType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 6, 1, 2),
    _CaqQueueType_Type()
)
caqQueueType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqQueueType.setStatus("current")
if mibBuilder.loadTexts:
    caqQueueType.setDescription("Indicates the queue type.")
_CaqQueueNumber_Type = CaqQueueNumber
_CaqQueueNumber_Object = MibTableColumn
caqQueueNumber = _CaqQueueNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 6, 1, 3),
    _CaqQueueNumber_Type()
)
caqQueueNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqQueueNumber.setStatus("current")
if mibBuilder.loadTexts:
    caqQueueNumber.setDescription("Indicates queue number.")


class _CaqQueueWrrWeight_Type(Unsigned32):
    """Custom type caqQueueWrrWeight based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CaqQueueWrrWeight_Type.__name__ = "Unsigned32"
_CaqQueueWrrWeight_Object = MibTableColumn
caqQueueWrrWeight = _CaqQueueWrrWeight_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 6, 1, 4),
    _CaqQueueWrrWeight_Type()
)
caqQueueWrrWeight.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqQueueWrrWeight.setStatus("current")
if mibBuilder.loadTexts:
    caqQueueWrrWeight.setDescription("This object is to configure the weight for the specified queue type and for the specified direction.")


class _CaqQueueBufferSizeRatio_Type(Unsigned32):
    """Custom type caqQueueBufferSizeRatio based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 99),
    )


_CaqQueueBufferSizeRatio_Type.__name__ = "Unsigned32"
_CaqQueueBufferSizeRatio_Object = MibTableColumn
caqQueueBufferSizeRatio = _CaqQueueBufferSizeRatio_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 6, 1, 5),
    _CaqQueueBufferSizeRatio_Type()
)
caqQueueBufferSizeRatio.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqQueueBufferSizeRatio.setStatus("current")
if mibBuilder.loadTexts:
    caqQueueBufferSizeRatio.setUnits("percent")
if mibBuilder.loadTexts:
    caqQueueBufferSizeRatio.setDescription("Indicates the percentage of ingress or egress packet buffer memory allocated to the specified queue.")
_CaqDscpMutationMapTable_Object = MibTable
caqDscpMutationMapTable = _CaqDscpMutationMapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 7)
)
if mibBuilder.loadTexts:
    caqDscpMutationMapTable.setStatus("current")
if mibBuilder.loadTexts:
    caqDscpMutationMapTable.setDescription("The table provides the DSCP mutation mapping configuration on the device. This table is only instantiated if DSCP Mutation is supported by the device.")
_CaqDscpMutationMapEntry_Object = MibTableRow
caqDscpMutationMapEntry = _CaqDscpMutationMapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 7, 1)
)
caqDscpMutationMapEntry.setIndexNames(
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqDscpMutationTableId"),
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqDscpMutationOldDscp"),
)
if mibBuilder.loadTexts:
    caqDscpMutationMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqDscpMutationMapEntry.setDescription("Each row contains the mapping from old DSCP value to new DSCP value per specific mutation table.")
_CaqDscpMutationTableId_Type = Unsigned32
_CaqDscpMutationTableId_Object = MibTableColumn
caqDscpMutationTableId = _CaqDscpMutationTableId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 7, 1, 1),
    _CaqDscpMutationTableId_Type()
)
caqDscpMutationTableId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqDscpMutationTableId.setStatus("current")
if mibBuilder.loadTexts:
    caqDscpMutationTableId.setDescription("The mutation table ID number.")
_CaqDscpMutationOldDscp_Type = Dscp
_CaqDscpMutationOldDscp_Object = MibTableColumn
caqDscpMutationOldDscp = _CaqDscpMutationOldDscp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 7, 1, 2),
    _CaqDscpMutationOldDscp_Type()
)
caqDscpMutationOldDscp.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqDscpMutationOldDscp.setStatus("current")
if mibBuilder.loadTexts:
    caqDscpMutationOldDscp.setDescription("The old DSCP value.")
_CaqDscpMutationNewDscp_Type = Dscp
_CaqDscpMutationNewDscp_Object = MibTableColumn
caqDscpMutationNewDscp = _CaqDscpMutationNewDscp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 7, 1, 3),
    _CaqDscpMutationNewDscp_Type()
)
caqDscpMutationNewDscp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqDscpMutationNewDscp.setStatus("current")
if mibBuilder.loadTexts:
    caqDscpMutationNewDscp.setDescription("The new DSCP value which the old DSCP values maps to for a specific mutation table. The default mapping of old DSCP to new DSCP for mutation purpose is the identity function. That is: 63 -> 63 62 -> 62 ... 31 -> 31 ... 2 -> 2 1 -> 1 0 -> 0.")
_CaqVlanMutationIdMapTable_Object = MibTable
caqVlanMutationIdMapTable = _CaqVlanMutationIdMapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 8)
)
if mibBuilder.loadTexts:
    caqVlanMutationIdMapTable.setStatus("current")
if mibBuilder.loadTexts:
    caqVlanMutationIdMapTable.setDescription("The table provides the VLAN to mutation table mapping configuration on the device. This table is only instantiated if DSCP Mutation is supported by the device.")
_CaqVlanMutationIdMapEntry_Object = MibTableRow
caqVlanMutationIdMapEntry = _CaqVlanMutationIdMapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 8, 1)
)
caqVlanMutationIdMapEntry.setIndexNames(
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqVlanMutationIndex"),
)
if mibBuilder.loadTexts:
    caqVlanMutationIdMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqVlanMutationIdMapEntry.setDescription("When the first time a VLAN is created in a device supporting this table, a corresponding entry of this table will be added. The value of caqVlanMutationTableId object in such row will be initialized to 0.")
_CaqVlanMutationIndex_Type = VlanIndex
_CaqVlanMutationIndex_Object = MibTableColumn
caqVlanMutationIndex = _CaqVlanMutationIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 8, 1, 1),
    _CaqVlanMutationIndex_Type()
)
caqVlanMutationIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqVlanMutationIndex.setStatus("current")
if mibBuilder.loadTexts:
    caqVlanMutationIndex.setDescription("Indicates the VLAN number.")
_CaqVlanMutationTableId_Type = Unsigned32
_CaqVlanMutationTableId_Object = MibTableColumn
caqVlanMutationTableId = _CaqVlanMutationTableId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 8, 1, 2),
    _CaqVlanMutationTableId_Type()
)
caqVlanMutationTableId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqVlanMutationTableId.setStatus("current")
if mibBuilder.loadTexts:
    caqVlanMutationTableId.setDescription("Indicates the mutation table ID number. The value of this object should match one of caqDscpMutationTableId object value in caqDscpMutationMapTable. Mutation table 0 always provides the identity mapping.")
_CaqDscpRewriteEnabled_Type = TruthValue
_CaqDscpRewriteEnabled_Object = MibScalar
caqDscpRewriteEnabled = _CaqDscpRewriteEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 9),
    _CaqDscpRewriteEnabled_Type()
)
caqDscpRewriteEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqDscpRewriteEnabled.setStatus("current")
if mibBuilder.loadTexts:
    caqDscpRewriteEnabled.setDescription("Indicates whether DSCP rewrite is enabled or disabled in the device. if true(1), all outgoing packets will have their DSCP value rewrited based on the result of classification, policing or DSCP mutation configured in the device. if false(2), all outgoing packets will have their DSCP values as when they arrived.")


class _CaqMacPktClassifyVlansLow_Type(OctetString):
    """Custom type caqMacPktClassifyVlansLow based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 256),
    )


_CaqMacPktClassifyVlansLow_Type.__name__ = "OctetString"
_CaqMacPktClassifyVlansLow_Object = MibScalar
caqMacPktClassifyVlansLow = _CaqMacPktClassifyVlansLow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 10),
    _CaqMacPktClassifyVlansLow_Type()
)
caqMacPktClassifyVlansLow.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqMacPktClassifyVlansLow.setStatus("current")
if mibBuilder.loadTexts:
    caqMacPktClassifyVlansLow.setDescription("A string of octets containing one bit per VLAN for VLANs with VlanIndex value of 0 to 2047. The first octet corresponds to VLANs with VlanIndex values of 0 through 7; the second octet to VLANs 8 through 15; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. For each VLAN, if Ethernet packet classify feature is enabled then the bit corresponding to that VLAN is set to '1'. Note that if the length of this string is less than 256 octets, any 'missing' octets are assumed to contain the value zero. A NMS may omit any zero-valued octets from the end of this string in order to reduce SetPDU size, and the agent may also omit zero-valued trailing octets, to reduce the size of GetResponse PDUs.")


class _CaqMacPktClassifyVlansHigh_Type(OctetString):
    """Custom type caqMacPktClassifyVlansHigh based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 256),
    )


_CaqMacPktClassifyVlansHigh_Type.__name__ = "OctetString"
_CaqMacPktClassifyVlansHigh_Object = MibScalar
caqMacPktClassifyVlansHigh = _CaqMacPktClassifyVlansHigh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 1, 11),
    _CaqMacPktClassifyVlansHigh_Type()
)
caqMacPktClassifyVlansHigh.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqMacPktClassifyVlansHigh.setStatus("current")
if mibBuilder.loadTexts:
    caqMacPktClassifyVlansHigh.setDescription("A string of octets containing one bit per VLAN for VLANs with VlanIndex value of 2048 to 4095. The first octet corresponds to VLANs with VlanIndex values of 2048 through 2055; the second octet to VLANs 2056 through 2063; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. For each VLAN, if Ethernet packet classify feature is enabled then the bit corresponding to that VLAN is set to '1'. Note that if the length of this string is less than 256 octets, any 'missing' octets are assumed to contain the value zero. A NMS may omit any zero-valued octets from the end of this string in order to reduce SetPDU size, and the agent may also omit zero-valued trailing octets, to reduce the size of GetResponse PDUs.")
_CaqInterfaceObjects_ObjectIdentity = ObjectIdentity
caqInterfaceObjects = _CaqInterfaceObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 2)
)
_CaqIfConfigTable_Object = MibTable
caqIfConfigTable = _CaqIfConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 2, 1)
)
if mibBuilder.loadTexts:
    caqIfConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    caqIfConfigTable.setDescription("This table describes the trust state and the default Cos value configured at each physical interface. It also indicates whether an ACL attached to a Qos capable physical interface is applied per VLAN or per physical interface if the platform supports ACL configuration.")
_CaqIfConfigEntry_Object = MibTableRow
caqIfConfigEntry = _CaqIfConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 2, 1, 1)
)
caqIfConfigEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    caqIfConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqIfConfigEntry.setDescription("The index of this table is the ifIndex of a physical port with QoS capability.")
_CaqIfCos_Type = QosLayer2Cos
_CaqIfCos_Object = MibTableColumn
caqIfCos = _CaqIfCos_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 2, 1, 1, 1),
    _CaqIfCos_Type()
)
caqIfCos.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqIfCos.setStatus("current")
if mibBuilder.loadTexts:
    caqIfCos.setDescription("This object indicates the default Cos value configured at this physical interface. This default value will be assigned to packet which does not have a Cos value in its layer-2 header when the packet arrives at this interface.")


class _CaqIfTrustStateConfig_Type(Integer32):
    """Custom type caqIfTrustStateConfig based on Integer32"""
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
        *(("untrusted", 1),
          ("trustCoS", 2),
          ("trustIpPrec", 3),
          ("trustDscp", 4))
    )


_CaqIfTrustStateConfig_Type.__name__ = "Integer32"
_CaqIfTrustStateConfig_Object = MibTableColumn
caqIfTrustStateConfig = _CaqIfTrustStateConfig_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 2, 1, 1, 2),
    _CaqIfTrustStateConfig_Type()
)
caqIfTrustStateConfig.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqIfTrustStateConfig.setStatus("current")
if mibBuilder.loadTexts:
    caqIfTrustStateConfig.setDescription("This object is used to set the trust state of an interface. (whether the packets arriving at an interface are trusted to carry the correct data for classification.) If the object is untrusted(1), then the DSCP assigned to the packet is the DSCP specified by classification rule obtained from the matching ACE (Access Control Entry). ACE is a filter that is used to identify flows with certain characteristics. It includes fields such as ingress/egress ports, L2 addresses, L3 addresses , TCP/UDP port number. If this object is trustCoS(2), then the DSCP assigned to the packet is the layer2 CoS of the packet mapped to a DSCP by the CoS-to-DSCP mapping defined in object caqCosToDscpDscp. When this object is trustIpPrec(3), a DSCP is assigned to an IP packet according to the IP-Precedence-to-DSCP mapping defined by the values contained in caqIpPrecToDscpTable. For non-IP packets, trustIpPrec(3) has identical behavior as trustCoS(2). When this object is trustDscp(4), the DSCP contained in an IP packet is trusted as being the correct value to assign to it. For non-IP packets, trustDscp(4) has identical behavior as trustCoS(2).")


class _CaqIfAclBase_Type(Integer32):
    """Custom type caqIfAclBase based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("vlan", 1),
          ("port", 2))
    )


_CaqIfAclBase_Type.__name__ = "Integer32"
_CaqIfAclBase_Object = MibTableColumn
caqIfAclBase = _CaqIfAclBase_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 2, 1, 1, 3),
    _CaqIfAclBase_Type()
)
caqIfAclBase.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqIfAclBase.setStatus("current")
if mibBuilder.loadTexts:
    caqIfAclBase.setDescription("For a given physical interface, this object indicates whether packets arriving at that interface are classified and policed based on port's ACL or based on the ACL of the VLAN which the port belongs to. This object is only instantiated if the platform support ACL configuration.")


class _CaqIfTrustDevice_Type(Bits):
    """Custom type caqIfTrustDevice based on Bits"""
    namedValues = NamedValues(
        ("trustCiscoIPPhone", 0)
    )

_CaqIfTrustDevice_Type.__name__ = "Bits"
_CaqIfTrustDevice_Object = MibTableColumn
caqIfTrustDevice = _CaqIfTrustDevice_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 2, 1, 1, 4),
    _CaqIfTrustDevice_Type()
)
caqIfTrustDevice.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqIfTrustDevice.setStatus("current")
if mibBuilder.loadTexts:
    caqIfTrustDevice.setDescription("For a given physical interface, this object indicates the restriction on trusting only a specific type of device which is connected to this interface to carry the correct data for classification. trustCiscoIPPhone(0) indicates that there is a restriction on trusting only ciscoIPPhone to carry the correct data for classification. If there is no bits turned on, any device connected to this interface is trusted to carry the correct data for clarification. This object is only instantiated if the platform supports trust device configuration.")


class _CaqIfOperTrustState_Type(Integer32):
    """Custom type caqIfOperTrustState based on Integer32"""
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


_CaqIfOperTrustState_Type.__name__ = "Integer32"
_CaqIfOperTrustState_Object = MibTableColumn
caqIfOperTrustState = _CaqIfOperTrustState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 2, 1, 1, 5),
    _CaqIfOperTrustState_Type()
)
caqIfOperTrustState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIfOperTrustState.setStatus("current")
if mibBuilder.loadTexts:
    caqIfOperTrustState.setDescription("This object is used to indicate the operational trust state of an interface. The operational trust state may or may not be identical to the config trust state denoted by caqIfTrustStateConfig. The value of this object depends on the runtime conditions such as whether the interface is configured to trust a certain type of device as denoted by caqIfTrustDevice as well as whether a device of the trusted type is connected to the interface. For example, if the interface is configured to only trust Cisco IP Phone and the phone is not connected to the interface at runtime, the operational trust state of this interface will have the untrusted(1) value even if the trustCoS(2) value is configured in caqIfTrustStateConfig. This object is only instantiated if the platform supports trust device configuration. If the object is untrusted(1), then the DSCP assigned to the packet is the DSCP specified by classification rule obtained from the matching ACE (Access Control Entry). ACE is a filter that is used to identify flows with certain characteristics. It includes fields such as ingress/egress ports, L2 addresses, L3 addresses , TCP/UDP port number. If this object is trustCoS(2), then the DSCP assigned to the packet is the layer2 CoS of the packet mapped to a DSCP by the CoS-to-DSCP mapping defined in object caqCosToDscpDscp. When this object is trustIpPrec(3), a DSCP is assigned to an IP packet according to the IP-Precedence-to-DSCP mapping defined by the values contained in caqIpPrecToDscpTable. For non-IP packets, trustIpPrec(3) has identical behavior as trustCoS(2). When this object is trustDscp(4), the DSCP contained in an IP packet is trusted as being the correct value to assign to it. For non-IP packets, trustDscp(4) has identical behavior as trustCoS(2).")
_CaqClassifierTable_Object = MibTable
caqClassifierTable = _CaqClassifierTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 2, 2)
)
if mibBuilder.loadTexts:
    caqClassifierTable.setStatus("current")
if mibBuilder.loadTexts:
    caqClassifierTable.setDescription("This table identifies which ACLs are in use on which interfaces. Some devices may impose constraints on the number of ACLs that can be attached to each interface; for example a constraint that at most three Qos ACLs, one for each type: IP, IPX and MAC, and at most three Security ACLs, one for each type: IP, IPX and MAC, can be attached to an interface.")
_CaqClassifierEntry_Object = MibTableRow
caqClassifierEntry = _CaqClassifierEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 2, 2, 1)
)
caqClassifierEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqClassifierAclType"),
    (1, "CISCO-CATOS-ACL-QOS-MIB", "caqClassifierAclName"),
)
if mibBuilder.loadTexts:
    caqClassifierEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqClassifierEntry.setDescription("An entry identifies that a particular ACL is in use on a particular interface. An interface can be a physical port or a VLAN.")


class _CaqClassifierAclType_Type(Integer32):
    """Custom type caqClassifierAclType based on Integer32"""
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
        *(("ipQos", 1),
          ("ipxQos", 2),
          ("macQos", 3),
          ("ipSecurity", 4),
          ("ipxSecurity", 5),
          ("macSecurity", 6))
    )


_CaqClassifierAclType_Type.__name__ = "Integer32"
_CaqClassifierAclType_Object = MibTableColumn
caqClassifierAclType = _CaqClassifierAclType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 2, 2, 1, 1),
    _CaqClassifierAclType_Type()
)
caqClassifierAclType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqClassifierAclType.setStatus("current")
if mibBuilder.loadTexts:
    caqClassifierAclType.setDescription("Indicates the type of ACL attached to this interface. ipQos(1) indicates that this ACL is an IP Qos ACL. ipxQos(2) indicates that this ACL is an IPX Qos ACL. macQos(3) indicates that this ACL is a MAC Qos ACL. ipSecurity(4) indicates that this ACL is an IP Security ACL. ipxSecurity(5) indicates that this ACL is an IPX Security ACL. macSecurity(6) indicates that this ACL is a MAC Security ACL.")
_CaqClassifierAclName_Type = CaqAclName
_CaqClassifierAclName_Object = MibTableColumn
caqClassifierAclName = _CaqClassifierAclName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 2, 2, 1, 2),
    _CaqClassifierAclName_Type()
)
caqClassifierAclName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqClassifierAclName.setStatus("current")
if mibBuilder.loadTexts:
    caqClassifierAclName.setDescription("Indicates the ACL name which should exist in the ACL tables e.g. in caqIpAceTable. This ACL can be a Qos ACL or a Security ACL.")
_CaqClassifierMapStatus_Type = RowStatus
_CaqClassifierMapStatus_Object = MibTableColumn
caqClassifierMapStatus = _CaqClassifierMapStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 2, 2, 1, 3),
    _CaqClassifierMapStatus_Type()
)
caqClassifierMapStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqClassifierMapStatus.setStatus("current")
if mibBuilder.loadTexts:
    caqClassifierMapStatus.setDescription("The status of this classifier conceptual row entry. An entry may not exist in the active state unless the ACL name denoted by caqClassifierAclName object in the entry exist and active (i.e. its RowStatus object is active(1)) in an ACL table. Once a row becomes active, value in any other column within such row cannot be modified except by setting caqClassifierMapStatus to notInService(2) for such row.")


class _CaqClassifierMapDirection_Type(Bits):
    """Custom type caqClassifierMapDirection based on Bits"""
    defaultBinValue = "1"

    namedValues = NamedValues(
        *(("ingress", 0),
          ("egress", 1))
    )

_CaqClassifierMapDirection_Type.__name__ = "Bits"
_CaqClassifierMapDirection_Object = MibTableColumn
caqClassifierMapDirection = _CaqClassifierMapDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 2, 2, 1, 4),
    _CaqClassifierMapDirection_Type()
)
caqClassifierMapDirection.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqClassifierMapDirection.setStatus("current")
if mibBuilder.loadTexts:
    caqClassifierMapDirection.setDescription("Indicates whether this ACL are to be attached to ingress or egress direction.")
_CaqIfSecurityAclConfigTable_Object = MibTable
caqIfSecurityAclConfigTable = _CaqIfSecurityAclConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 2, 3)
)
if mibBuilder.loadTexts:
    caqIfSecurityAclConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    caqIfSecurityAclConfigTable.setDescription("A list of the interfaces which support the security ACL feature.")
_CaqIfSecurityAclConfigEntry_Object = MibTableRow
caqIfSecurityAclConfigEntry = _CaqIfSecurityAclConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 2, 3, 1)
)
caqIfSecurityAclConfigEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    caqIfSecurityAclConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqIfSecurityAclConfigEntry.setDescription("An entry contains configuration information about a security ACL mapped to a interface which is capable for this feature.")


class _CaqIfSecurityAclBase_Type(Integer32):
    """Custom type caqIfSecurityAclBase based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("port", 1),
          ("vlan", 2),
          ("merge", 3))
    )


_CaqIfSecurityAclBase_Type.__name__ = "Integer32"
_CaqIfSecurityAclBase_Object = MibTableColumn
caqIfSecurityAclBase = _CaqIfSecurityAclBase_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 2, 3, 1, 1),
    _CaqIfSecurityAclBase_Type()
)
caqIfSecurityAclBase.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqIfSecurityAclBase.setStatus("current")
if mibBuilder.loadTexts:
    caqIfSecurityAclBase.setDescription("The security ACL configuration mode for an interface. Setting this variable to the value port(1) will cause the packets (L3 forwarded packets and L2 packets) arriving at that interface to be filtered based on the ACL mapped to that interface. Setting this variable to the value vlan(2) will cause the packets (L3 forwarded packets and L2 packets) arriving at that access interface to be filtered based on two ACL(the router's ACL and the ACL of the VLAN to which the interface belongs). If it is a trunking interface, the vlan-tag packets will be filtered based on the ACL of the tag-vlan. Setting this variable to the value merge(3) will merge the physical interface ACL, the VLAN ACL and the router ACL together to emulate the logical serial model shown below. L3 only Port ACL -> VLAN ACL -> Router ACL -> Router ACL -> VLAN ACL physical ingress ingress egress egress interface")
_CaqIpOperClassifierTable_Object = MibTable
caqIpOperClassifierTable = _CaqIpOperClassifierTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 2, 4)
)
if mibBuilder.loadTexts:
    caqIpOperClassifierTable.setStatus("current")
if mibBuilder.loadTexts:
    caqIpOperClassifierTable.setDescription("This table identifies which operational IP ACLs are in use on which interfaces.")
_CaqIpOperClassifierEntry_Object = MibTableRow
caqIpOperClassifierEntry = _CaqIpOperClassifierEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 2, 4, 1)
)
caqIpOperClassifierEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqIpOperAclFeature"),
)
if mibBuilder.loadTexts:
    caqIpOperClassifierEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqIpOperClassifierEntry.setDescription("An entry in this table identifies operational IP ACLs that are currently in use on a particular interface. An interface can be a physical port or a VLAN.")


class _CaqIpOperAclFeature_Type(Integer32):
    """Custom type caqIpOperAclFeature based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("ingressIpQos", 1),
          ("egressIpQos", 2),
          ("ipSecurity", 3))
    )


_CaqIpOperAclFeature_Type.__name__ = "Integer32"
_CaqIpOperAclFeature_Object = MibTableColumn
caqIpOperAclFeature = _CaqIpOperAclFeature_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 2, 4, 1, 1),
    _CaqIpOperAclFeature_Type()
)
caqIpOperAclFeature.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqIpOperAclFeature.setStatus("current")
if mibBuilder.loadTexts:
    caqIpOperAclFeature.setDescription("An index indicates the feature to which the operational IP ACLs mapped at this interface are applied. 'ingressIpQos' indicates the ACL mapped at this interface is used to classify ingress IP traffic for QoS feature. 'egressIpQos' indicates the ACL mapped at this interface is used to classify egress IP traffic for QoS feature. 'ipSecurity' indicates the ACL mapped at this interface is used to classify IP traffic for security feature.")
_CaqIpOperAclName_Type = SnmpAdminString
_CaqIpOperAclName_Object = MibTableColumn
caqIpOperAclName = _CaqIpOperAclName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 2, 4, 1, 2),
    _CaqIpOperAclName_Type()
)
caqIpOperAclName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpOperAclName.setStatus("current")
if mibBuilder.loadTexts:
    caqIpOperAclName.setDescription("This object indicates the name of an operational IP ACL which is mapped at this interface to classify IP traffic for feature denoted by caqIpOperAclFeature object.")


class _CaqIpOperAclMapSource_Type(Bits):
    """Custom type caqIpOperAclMapSource based on Bits"""
    namedValues = NamedValues(
        *(("configured", 0),
          ("dot1x", 1),
          ("macAuth", 2),
          ("webAuth", 3),
          ("eou", 4))
    )

_CaqIpOperAclMapSource_Type.__name__ = "Bits"
_CaqIpOperAclMapSource_Object = MibTableColumn
caqIpOperAclMapSource = _CaqIpOperAclMapSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 2, 4, 1, 3),
    _CaqIpOperAclMapSource_Type()
)
caqIpOperAclMapSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpOperAclMapSource.setStatus("current")
if mibBuilder.loadTexts:
    caqIpOperAclMapSource.setDescription("This object indicates the sources that map the operational IP ACLs at this interface. 'configured' indicates that the ACL mapping is introduced by manual configuration through CLI or an NMS application. 'dot1x' indicates that the ACL mapping is introduced by the operation of 802.1x feature. 'macAuth' indicates that the ACL mapping is introduced by the operation of Mac Authentication Bypass feature. 'webAuth' indicates that the ACL mapping is introduced by the operation of Web Authentication feature. 'eou' indicates that the ACL mapping is introduced by the operation of Extensible Authentication Protocol over UDP (EOU) feature.")
_CaqDownloadClassifierTable_Object = MibTable
caqDownloadClassifierTable = _CaqDownloadClassifierTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 2, 5)
)
if mibBuilder.loadTexts:
    caqDownloadClassifierTable.setStatus("current")
if mibBuilder.loadTexts:
    caqDownloadClassifierTable.setDescription("This table identifies ACLs assignment to capable interface which is downloaded using different security features.")
_CaqDownloadClassifierEntry_Object = MibTableRow
caqDownloadClassifierEntry = _CaqDownloadClassifierEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 2, 5, 1)
)
caqDownloadClassifierEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqDownloadAclFeature"),
)
if mibBuilder.loadTexts:
    caqDownloadClassifierEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqDownloadClassifierEntry.setDescription("An entry identifies ACLs assignment on a capable physical interface.")


class _CaqDownloadAclFeature_Type(Integer32):
    """Custom type caqDownloadAclFeature based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("ingressIpQos", 1),
          ("egressIpQos", 2),
          ("ipSecurity", 3))
    )


_CaqDownloadAclFeature_Type.__name__ = "Integer32"
_CaqDownloadAclFeature_Object = MibTableColumn
caqDownloadAclFeature = _CaqDownloadAclFeature_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 2, 5, 1, 1),
    _CaqDownloadAclFeature_Type()
)
caqDownloadAclFeature.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqDownloadAclFeature.setStatus("current")
if mibBuilder.loadTexts:
    caqDownloadAclFeature.setDescription("This object indicates the feature that ACLs mapped at this interface is used for. 'ingressIpQos' indicates the ACL mapped at this interface is used to classify ingress IP traffic for QoS feature. 'egressIpQos' indicates the ACL mapped at this interface is used to classify egress IP traffic for QoS feature. 'ipSecurity' indicates the ACL mapped at this interface is used to classify IP traffic for security feature.")
_CaqDownloadClassifierAclName_Type = CaqAclName
_CaqDownloadClassifierAclName_Object = MibTableColumn
caqDownloadClassifierAclName = _CaqDownloadClassifierAclName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 2, 5, 1, 2),
    _CaqDownloadClassifierAclName_Type()
)
caqDownloadClassifierAclName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqDownloadClassifierAclName.setStatus("current")
if mibBuilder.loadTexts:
    caqDownloadClassifierAclName.setDescription("This object indicates the ACL name mapped to this interface to classify traffic for a specific feature denoted by the corresponding caqDownloadAclFeature.")


class _CaqDownloadMapSource_Type(Integer32):
    """Custom type caqDownloadMapSource based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("dot1x", 1),
          ("macAuth", 2))
    )


_CaqDownloadMapSource_Type.__name__ = "Integer32"
_CaqDownloadMapSource_Object = MibTableColumn
caqDownloadMapSource = _CaqDownloadMapSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 2, 5, 1, 3),
    _CaqDownloadMapSource_Type()
)
caqDownloadMapSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqDownloadMapSource.setStatus("current")
if mibBuilder.loadTexts:
    caqDownloadMapSource.setDescription("This object indicates the source that maps the ACLs at this interface. 'dot1x' indicates that the ACL mapping is introduced by the operation of 802.1x feature. 'macAuth' indicates that the ACL mapping is introduced by the operation of Mac Authentication Bypass feature.")


class _CaqDownloadAclType_Type(Integer32):
    """Custom type caqDownloadAclType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("pacl", 1),
          ("vacl", 2))
    )


_CaqDownloadAclType_Type.__name__ = "Integer32"
_CaqDownloadAclType_Object = MibTableColumn
caqDownloadAclType = _CaqDownloadAclType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 2, 5, 1, 4),
    _CaqDownloadAclType_Type()
)
caqDownloadAclType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqDownloadAclType.setStatus("current")
if mibBuilder.loadTexts:
    caqDownloadAclType.setDescription("This object indicates the type of the ACL. 'pacl' indicates this is a port-based ACL. 'vacl' indicates this is a VLAN-based ACL.")
_CaqAclObjects_ObjectIdentity = ObjectIdentity
caqAclObjects = _CaqAclObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3)
)


class _CaqAclCapabilities_Type(Bits):
    """Custom type caqAclCapabilities based on Bits"""
    namedValues = NamedValues(
        *(("ipQos", 0),
          ("ipxQos", 1),
          ("macQos", 2),
          ("ipSecurity", 3),
          ("ipxSecurity", 4),
          ("macSecurity", 5))
    )

_CaqAclCapabilities_Type.__name__ = "Bits"
_CaqAclCapabilities_Object = MibScalar
caqAclCapabilities = _CaqAclCapabilities_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 1),
    _CaqAclCapabilities_Type()
)
caqAclCapabilities.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqAclCapabilities.setStatus("current")
if mibBuilder.loadTexts:
    caqAclCapabilities.setDescription("Indicates what ACL capabilities are supported on the device. An ACL belongs to one of the following types: IP, IPX and MAC. Furthermore, an ACL can be used for either QoS or Security feature. If ipQos(0) bit is turned on, caqIpAceTable can be instantiated for Qos feature, otherwise it can not. If ipxQos(1) bit is turned on, caqIpxAceTable can be instantiated for Qos feature, otherwise it can not. If macQos(2) bit is turned on, caqMacAceTable can be instantiated for Qos feature, otherwise it can not. If ipSecurity(3) bit is turned on, caqIpAceTable can be instantiated for Security feature, otherwise it can not. If ipxSecurity(4) bit is turned on, caqIpxAceTable can be instantiated for Security feature, otherwise it can not. If macSecurity(5) bit is turned on, caqMacAceTable can be instantiated for Security feature, otherwise it can not.")
_CaqIpAceTable_Object = MibTable
caqIpAceTable = _CaqIpAceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 2)
)
if mibBuilder.loadTexts:
    caqIpAceTable.setStatus("current")
if mibBuilder.loadTexts:
    caqIpAceTable.setDescription("This table contains a list of IP ACEs. Each ACE consists of a filter specification and behavior associated with it which describes what action to carry out on packets which match. An ACL is defined as the set of ACEs of the same type (all QoS, or all Security). Within a feature (qos or security), each ACE is named by a combination of an AclName and an ACE index, such that all the ACEs which are named using the same AclName are part of the same ACL.")
_CaqIpAceEntry_Object = MibTableRow
caqIpAceEntry = _CaqIpAceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 2, 1)
)
caqIpAceEntry.setIndexNames(
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqIpAceFeature"),
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqIpAclName"),
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqIpAceIndex"),
)
if mibBuilder.loadTexts:
    caqIpAceEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqIpAceEntry.setDescription("An entry defines an ACE, consisting of a set of match criteria. For a packet to match an entry, it has to match all the criteria specified in that entry.")


class _CaqIpAceFeature_Type(Integer32):
    """Custom type caqIpAceFeature based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("qos", 1),
          ("security", 2))
    )


_CaqIpAceFeature_Type.__name__ = "Integer32"
_CaqIpAceFeature_Object = MibTableColumn
caqIpAceFeature = _CaqIpAceFeature_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 2, 1, 1),
    _CaqIpAceFeature_Type()
)
caqIpAceFeature.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqIpAceFeature.setStatus("current")
if mibBuilder.loadTexts:
    caqIpAceFeature.setDescription("Indicates whether this entry is a Qos ACL or Security ACL. ACEs belongs to the same ACL should have the same value for this object.")
_CaqIpAclName_Type = CaqAclName
_CaqIpAclName_Object = MibTableColumn
caqIpAclName = _CaqIpAclName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 2, 1, 2),
    _CaqIpAclName_Type()
)
caqIpAclName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqIpAclName.setStatus("current")
if mibBuilder.loadTexts:
    caqIpAclName.setDescription("The name of an ACL. Within a feature (qos or security), the name is unique across all of the ACL tables that identifies the list to which the entry belongs in the device.")


class _CaqIpAceIndex_Type(Unsigned32):
    """Custom type caqIpAceIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CaqIpAceIndex_Type.__name__ = "Unsigned32"
_CaqIpAceIndex_Object = MibTableColumn
caqIpAceIndex = _CaqIpAceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 2, 1, 3),
    _CaqIpAceIndex_Type()
)
caqIpAceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqIpAceIndex.setStatus("current")
if mibBuilder.loadTexts:
    caqIpAceIndex.setDescription("The index of an ACE within an ACL.")


class _CaqIpAceMatchedAction_Type(Unsigned32):
    """Custom type caqIpAceMatchedAction based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CaqIpAceMatchedAction_Type.__name__ = "Unsigned32"
_CaqIpAceMatchedAction_Object = MibTableColumn
caqIpAceMatchedAction = _CaqIpAceMatchedAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 2, 1, 4),
    _CaqIpAceMatchedAction_Type()
)
caqIpAceMatchedAction.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqIpAceMatchedAction.setStatus("current")
if mibBuilder.loadTexts:
    caqIpAceMatchedAction.setDescription("Indicates the action to be taken if a packet matches this ACE. If the value of this ACE's caqIpAceFeature object is: 'qos(1)', then this object contains the index of an active row in caqQosActionSelectTable. If the value of this ACE's caqIpAceFeature object is: 'security(2)', then this object contains the index of an active row in caqSecurityActionTable.")


class _CaqIpAceProtocolType_Type(Unsigned32):
    """Custom type caqIpAceProtocolType based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CaqIpAceProtocolType_Type.__name__ = "Unsigned32"
_CaqIpAceProtocolType_Object = MibTableColumn
caqIpAceProtocolType = _CaqIpAceProtocolType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 2, 1, 5),
    _CaqIpAceProtocolType_Type()
)
caqIpAceProtocolType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqIpAceProtocolType.setStatus("current")
if mibBuilder.loadTexts:
    caqIpAceProtocolType.setReference("RFC 1700, Assigned Numbers.")
if mibBuilder.loadTexts:
    caqIpAceProtocolType.setDescription("The protocol number field in the IP header used to indicate the higher layer protocol as specified in RFC 1700. A value value of 0 matches every IP packet. For example : 0 is IP, 1 is ICMP, 2 is IGMP, 4 is IP in IP encapsulation, 6 is TCP, 9 is IGRP, 17 is UDP, 47 is GRE, 50 is ESP, 51 is AH, 88 is IGRP, 89 is OSPF, 94 is KA9Q/NOS compatible IP over IP, 103 is PIMv2, 108 is PCP.")
_CaqIpAceAddrType_Type = InetAddressType
_CaqIpAceAddrType_Object = MibTableColumn
caqIpAceAddrType = _CaqIpAceAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 2, 1, 6),
    _CaqIpAceAddrType_Type()
)
caqIpAceAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpAceAddrType.setStatus("current")
if mibBuilder.loadTexts:
    caqIpAceAddrType.setDescription("The type of IP address used by this ACE entry.")
_CaqIpAceSrcIp_Type = InetAddress
_CaqIpAceSrcIp_Object = MibTableColumn
caqIpAceSrcIp = _CaqIpAceSrcIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 2, 1, 7),
    _CaqIpAceSrcIp_Type()
)
caqIpAceSrcIp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqIpAceSrcIp.setStatus("current")
if mibBuilder.loadTexts:
    caqIpAceSrcIp.setDescription("The specified source IP address. The packet's source address is AND-ed with the value of caqIpAceSrcIpMask and then compared against the value of this object. If this object value is 0.0.0.0, and the value of caqIpAceSrcIpMask object in the same entry is 255.255.255.255, this entry matches any source IP address.")
_CaqIpAceSrcIpMask_Type = InetAddress
_CaqIpAceSrcIpMask_Object = MibTableColumn
caqIpAceSrcIpMask = _CaqIpAceSrcIpMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 2, 1, 8),
    _CaqIpAceSrcIpMask_Type()
)
caqIpAceSrcIpMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqIpAceSrcIpMask.setStatus("current")
if mibBuilder.loadTexts:
    caqIpAceSrcIpMask.setDescription("The specified source IP address mask.")


class _CaqIpAceSrcPortOp_Type(Integer32):
    """Custom type caqIpAceSrcPortOp based on Integer32"""
    defaultValue = 1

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
        *(("noOperator", 1),
          ("lt", 2),
          ("gt", 3),
          ("eq", 4),
          ("neq", 5),
          ("range", 6))
    )


_CaqIpAceSrcPortOp_Type.__name__ = "Integer32"
_CaqIpAceSrcPortOp_Object = MibTableColumn
caqIpAceSrcPortOp = _CaqIpAceSrcPortOp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 2, 1, 9),
    _CaqIpAceSrcPortOp_Type()
)
caqIpAceSrcPortOp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqIpAceSrcPortOp.setStatus("current")
if mibBuilder.loadTexts:
    caqIpAceSrcPortOp.setDescription("Indicates how a packet's source TCP/UDP port number is to be compared. If the caqIpAceProtocolType object in the same row does not indicate TCP or UDP, this object has to be 'noOperator(1)' and cannot be changed while this row is active, i.e., the value of caqIpAceStatus in the same row has the value 'active(1)'. 'noOperator(1)', which is the default value, means that no comparison is to be made with the source TCP/UDP port number. lt(2) means less than, gt(3) means greater than, eq(4) means equal, neq(5) means not equal. Those 4 operators are using the caqIpAceSrcPort object as an operand which is the only one needed. range(6) means that it compares the port value between two numbers, so this operator needs 2 operands. One operand is the starting port number of the range which is caqIpAceSrcPort object, and the other operand is the ending port number of the range which the caqIpAceSrcPortRange object is in.")


class _CaqIpAceSrcPort_Type(Unsigned32):
    """Custom type caqIpAceSrcPort based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CaqIpAceSrcPort_Type.__name__ = "Unsigned32"
_CaqIpAceSrcPort_Object = MibTableColumn
caqIpAceSrcPort = _CaqIpAceSrcPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 2, 1, 10),
    _CaqIpAceSrcPort_Type()
)
caqIpAceSrcPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqIpAceSrcPort.setStatus("current")
if mibBuilder.loadTexts:
    caqIpAceSrcPort.setDescription("The source port number of the TCP or UDP protocol. If the caqIpAceSrcPortOp object in the same row is range(6), this object will be the starting port number of the port range. This object cannot be configured if caqIpAceStatus in the same row is active(1) or caqIpAceSrcPortOp in the same row is noOperator(1).")


class _CaqIpAceSrcPortRange_Type(Unsigned32):
    """Custom type caqIpAceSrcPortRange based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CaqIpAceSrcPortRange_Type.__name__ = "Unsigned32"
_CaqIpAceSrcPortRange_Object = MibTableColumn
caqIpAceSrcPortRange = _CaqIpAceSrcPortRange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 2, 1, 11),
    _CaqIpAceSrcPortRange_Type()
)
caqIpAceSrcPortRange.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqIpAceSrcPortRange.setStatus("current")
if mibBuilder.loadTexts:
    caqIpAceSrcPortRange.setDescription("The source port number of the TCP or UDP protocol. If the caqIpAceSrcPortOp object in the same row is range(6), this object will be the ending port number of the port range. This object cannot be configured if caqIpAceStatus in the same row is active(1) or caqIpAceSrcPortOp in the same row is not range(6).")


class _CaqIpAceDestIp_Type(InetAddress):
    """Custom type caqIpAceDestIp based on InetAddress"""
    defaultHexValue = "00000000"


_CaqIpAceDestIp_Type.__name__ = "InetAddress"
_CaqIpAceDestIp_Object = MibTableColumn
caqIpAceDestIp = _CaqIpAceDestIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 2, 1, 12),
    _CaqIpAceDestIp_Type()
)
caqIpAceDestIp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqIpAceDestIp.setStatus("current")
if mibBuilder.loadTexts:
    caqIpAceDestIp.setDescription("The specified destination IP address. The packet's destination address is AND-ed with the value of caqIpAceDestIpMask and then compared against the value of this object. If this object value is 0.0.0.0 and the value of caqIpAceDestIpMask object in the same entry is 255.255.255.255, this entry matches any destination IP address.")


class _CaqIpAceDestIpMask_Type(InetAddress):
    """Custom type caqIpAceDestIpMask based on InetAddress"""
    defaultHexValue = "FFFFFFFF"


_CaqIpAceDestIpMask_Type.__name__ = "InetAddress"
_CaqIpAceDestIpMask_Object = MibTableColumn
caqIpAceDestIpMask = _CaqIpAceDestIpMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 2, 1, 13),
    _CaqIpAceDestIpMask_Type()
)
caqIpAceDestIpMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqIpAceDestIpMask.setStatus("current")
if mibBuilder.loadTexts:
    caqIpAceDestIpMask.setDescription("The specified destination IP address mask.")


class _CaqIpAceDestPortOp_Type(Integer32):
    """Custom type caqIpAceDestPortOp based on Integer32"""
    defaultValue = 1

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
        *(("noOperator", 1),
          ("lt", 2),
          ("gt", 3),
          ("eq", 4),
          ("neq", 5),
          ("range", 6))
    )


_CaqIpAceDestPortOp_Type.__name__ = "Integer32"
_CaqIpAceDestPortOp_Object = MibTableColumn
caqIpAceDestPortOp = _CaqIpAceDestPortOp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 2, 1, 14),
    _CaqIpAceDestPortOp_Type()
)
caqIpAceDestPortOp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqIpAceDestPortOp.setStatus("current")
if mibBuilder.loadTexts:
    caqIpAceDestPortOp.setDescription("Indicates how a packet's destination TCP/UDP port number is to be compared. If the caqIpAceProtocolType object in the same row does not indicate TCP or UDP, this object has to be 'noOperator(1)' and cannot be changed while this row is active, i.e., the value of caqIpAceStatus in the same row has the value 'active(1)'. 'noOperator(1)', which is the default value, means that no comparison is to be made with the destination TCP/UDP port number. lt(2) means less than. gt(3) means greater than. eq(4) means equal. neq(5) means not equal. Those 4 operators are using the caqIpAceDestPort object as an operand which is the only one needed. range(6) means that it compares the port value between two numbers, so this operator needs 2 operands. One operand is the starting port number of the range which is caqIpAceDestPort object, and the other operand is the ending port number of the range which the caqIpAceDestPortRange object is in.")


class _CaqIpAceDestPort_Type(Unsigned32):
    """Custom type caqIpAceDestPort based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CaqIpAceDestPort_Type.__name__ = "Unsigned32"
_CaqIpAceDestPort_Object = MibTableColumn
caqIpAceDestPort = _CaqIpAceDestPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 2, 1, 15),
    _CaqIpAceDestPort_Type()
)
caqIpAceDestPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqIpAceDestPort.setStatus("current")
if mibBuilder.loadTexts:
    caqIpAceDestPort.setDescription("The destination port number of the TCP or UDP protocol. If the caqIpAceDestPortOp object in the same row is range(6), this object will be the starting port number of the port range. This object cannot be configured if caqIpAceStatus in the same row is active(1) or caqIpAceDestPortOp in the same row is noOperator(1).")


class _CaqIpAceDestPortRange_Type(Unsigned32):
    """Custom type caqIpAceDestPortRange based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CaqIpAceDestPortRange_Type.__name__ = "Unsigned32"
_CaqIpAceDestPortRange_Object = MibTableColumn
caqIpAceDestPortRange = _CaqIpAceDestPortRange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 2, 1, 16),
    _CaqIpAceDestPortRange_Type()
)
caqIpAceDestPortRange.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqIpAceDestPortRange.setStatus("current")
if mibBuilder.loadTexts:
    caqIpAceDestPortRange.setDescription("The destination port number of the TCP or UDP protocol. If the caqIpAceDestPortOp object in the same row is range(6), this object will be the ending port number of the port range. This object cannot be configured if caqIpAceStatus in the same row is active(1) or caqIpAceDestPortOp in the same row is not range(6).")


class _CaqIpAceTosMatchCriteria_Type(Integer32):
    """Custom type caqIpAceTosMatchCriteria based on Integer32"""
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
        *(("none", 1),
          ("matchDscp", 2),
          ("matchIpPrec", 3))
    )


_CaqIpAceTosMatchCriteria_Type.__name__ = "Integer32"
_CaqIpAceTosMatchCriteria_Object = MibTableColumn
caqIpAceTosMatchCriteria = _CaqIpAceTosMatchCriteria_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 2, 1, 17),
    _CaqIpAceTosMatchCriteria_Type()
)
caqIpAceTosMatchCriteria.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqIpAceTosMatchCriteria.setStatus("current")
if mibBuilder.loadTexts:
    caqIpAceTosMatchCriteria.setDescription("Indicates what field of Tos octet in the packet header to be matched. none(1) means that there is no need to match the ToS octet. matchDscp(2) means that the DSCP value of packet header need to be matched. If this value is specified, the caqIpAceDscp object in the same row should be configured. matchIpPrec(3) means that the IpPrecedence value of packet header need to be matched. If this value is specifed, the caqIpAceIpPrec object in the same row should be configured.")


class _CaqIpAceIpPrec_Type(CaqIpPrecedence):
    """Custom type caqIpAceIpPrec based on CaqIpPrecedence"""
    defaultValue = 0


_CaqIpAceIpPrec_Type.__name__ = "CaqIpPrecedence"
_CaqIpAceIpPrec_Object = MibTableColumn
caqIpAceIpPrec = _CaqIpAceIpPrec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 2, 1, 18),
    _CaqIpAceIpPrec_Type()
)
caqIpAceIpPrec.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqIpAceIpPrec.setStatus("current")
if mibBuilder.loadTexts:
    caqIpAceIpPrec.setDescription("Specifies the IP precedence value to be matched against. This object could not be configured when the status of the entry, caqIpAceStatus, is active(1). The value of this object is ignored whenever the value of caqIpAceTosMatchCritial object is not matchIpPrec(3).")


class _CaqIpAceDscp_Type(Dscp):
    """Custom type caqIpAceDscp based on Dscp"""
    defaultValue = 0


_CaqIpAceDscp_Type.__name__ = "Dscp"
_CaqIpAceDscp_Object = MibTableColumn
caqIpAceDscp = _CaqIpAceDscp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 2, 1, 19),
    _CaqIpAceDscp_Type()
)
caqIpAceDscp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqIpAceDscp.setStatus("current")
if mibBuilder.loadTexts:
    caqIpAceDscp.setDescription("Specifies the Dscp value to be matched against. This object could not be configured when the status of the entry, caqIpAceStatus, is active(1). Packets can be matched the DSCP level from 0 to 63. The value of this object is ignored whenever the value of caqIpAceTosMatchCritial object is not matchDscp(2).")


class _CaqIpAceProtocolMatchCriteria_Type(Integer32):
    """Custom type caqIpAceProtocolMatchCriteria based on Integer32"""
    defaultValue = 1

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
              8)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("matchIgmpType", 2),
          ("matchIcmpType", 3),
          ("matchIcmpTypeAndCode", 4),
          ("matchEstablished", 5),
          ("matchSecurityId", 6),
          ("matchEapoudp", 7),
          ("matchUrlRedirect", 8))
    )


_CaqIpAceProtocolMatchCriteria_Type.__name__ = "Integer32"
_CaqIpAceProtocolMatchCriteria_Object = MibTableColumn
caqIpAceProtocolMatchCriteria = _CaqIpAceProtocolMatchCriteria_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 2, 1, 20),
    _CaqIpAceProtocolMatchCriteria_Type()
)
caqIpAceProtocolMatchCriteria.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqIpAceProtocolMatchCriteria.setStatus("current")
if mibBuilder.loadTexts:
    caqIpAceProtocolMatchCriteria.setDescription("Indicates what field in the packet header for ICMP or IGMP or TCP protocol or IPv4 ESP (Enscrypted Security Payload) to be matched. none(1) = no comparison is to be done for ICMP/IGMP/TCP/ESP. matchIgmpType(2) means that the Type field of IGMP protocol packet header needs to be matched. If this value is specified, the caqIpAceIgmpType object in the same row should be configured. matchIcmpType(3) means that the Type field of ICMP protocol packet header needs to be matched. If this value is specified, the caqIpAceIcmpType object in the same row should be configured. matchIcmpTypeAndCode(4) means that both the Type and Code fields of ICMP protocol packet header need to be matched. If this value is specified, the caqIpAceIcmpType and caqIpAceIcmpCode object in the same row should be configured. matchEstablished(5) means that a match occurs if the TCP packet has the ACK or RST bits set. The non matching case is that of the intial TCP packet to form a connection. matchSecurityId(6) means that the Security Association Identifier field of IPv4 ESP packet header needs to be matched. If this value is specified, the caqIpAceSecurityId object in the same row should be configured. matchEapoudp(7) means that this ACE needs to be matched against the criteria for EAP (Extensible Authentication Protocol) over UDP purpose. matchUrlRedirect(8) means that this ACE needs to be matched against the criteria for URL redirection purpose.")


class _CaqIpAceIcmpType_Type(Unsigned32):
    """Custom type caqIpAceIcmpType based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CaqIpAceIcmpType_Type.__name__ = "Unsigned32"
_CaqIpAceIcmpType_Object = MibTableColumn
caqIpAceIcmpType = _CaqIpAceIcmpType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 2, 1, 21),
    _CaqIpAceIcmpType_Type()
)
caqIpAceIcmpType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqIpAceIcmpType.setStatus("current")
if mibBuilder.loadTexts:
    caqIpAceIcmpType.setDescription("Indicates the message type of ICMP packets. The type is a number from 0 to 255. The value of this object is ignored whenever the value of caqIpAceProtocolMatchCritial object is not matchIcmpType(3) or matchIcmpTypeAndCode(4).")


class _CaqIpAceIcmpCode_Type(Unsigned32):
    """Custom type caqIpAceIcmpCode based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CaqIpAceIcmpCode_Type.__name__ = "Unsigned32"
_CaqIpAceIcmpCode_Object = MibTableColumn
caqIpAceIcmpCode = _CaqIpAceIcmpCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 2, 1, 22),
    _CaqIpAceIcmpCode_Type()
)
caqIpAceIcmpCode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqIpAceIcmpCode.setStatus("current")
if mibBuilder.loadTexts:
    caqIpAceIcmpCode.setDescription("Indicates the message code of ICMP packets. The code is a number from 0 to 255. The value of this object is ignored whenever the value of caqIpAceProtocolMatchCritial object is not matchIcmpTypeAndCode(4).")


class _CaqIpAceIgmpType_Type(Unsigned32):
    """Custom type caqIpAceIgmpType based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )


_CaqIpAceIgmpType_Type.__name__ = "Unsigned32"
_CaqIpAceIgmpType_Object = MibTableColumn
caqIpAceIgmpType = _CaqIpAceIgmpType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 2, 1, 23),
    _CaqIpAceIgmpType_Type()
)
caqIpAceIgmpType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqIpAceIgmpType.setStatus("current")
if mibBuilder.loadTexts:
    caqIpAceIgmpType.setDescription("Indicates the message type of IGMP packets. The code is a number from 0 to 15. The value of this object is ignored whenever the value of caqIpAceProtocolMatchCritial object is not matchIgmpType(2).")


class _CaqIpAceOrderPosition_Type(Unsigned32):
    """Custom type caqIpAceOrderPosition based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CaqIpAceOrderPosition_Type.__name__ = "Unsigned32"
_CaqIpAceOrderPosition_Object = MibTableColumn
caqIpAceOrderPosition = _CaqIpAceOrderPosition_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 2, 1, 24),
    _CaqIpAceOrderPosition_Type()
)
caqIpAceOrderPosition.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpAceOrderPosition.setStatus("current")
if mibBuilder.loadTexts:
    caqIpAceOrderPosition.setDescription("The ordering position of this ACE in the ACL. If this entry is not in active(1) state, this object has value of 0.")


class _CaqIpAceBeforePosition_Type(Unsigned32):
    """Custom type caqIpAceBeforePosition based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CaqIpAceBeforePosition_Type.__name__ = "Unsigned32"
_CaqIpAceBeforePosition_Object = MibTableColumn
caqIpAceBeforePosition = _CaqIpAceBeforePosition_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 2, 1, 25),
    _CaqIpAceBeforePosition_Type()
)
caqIpAceBeforePosition.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqIpAceBeforePosition.setStatus("current")
if mibBuilder.loadTexts:
    caqIpAceBeforePosition.setDescription("The object is to control the position of an ACE in the ACL. Indicates the order position of a new ACE before an active ACE which is already in the ACL. It means that the new ACE will replace the position of the ACE which the object specifies. For example, if there are 6 ACEs in an ACL, so the positions of those 6 ACEs will be 1, 2, 3, 4, 5, 6. If the user would like to add a new ACE and specifies 4 to be the value of this object, the old ACEs in positions, 4, 5, 6 will become 5, 6, 7 while the entry containing the new ACE is active. Be careful, for example, if the user would like to move an ACE whose position is 2 to before the ACE whose position is 5. He put the status of that entry to in-active and the position order will be 1, 2, 3, 4, 5. The old ACEs in positions 3, 4, 5, 6 becomes 2, 3, 4, 5. So, the user has to specify the object to 4, because the ACE in old position 5 has been moved to position 4. If not specified, the default value 0 will be used. And the new ACE is appended to the end of the ACL. 0 will be always returned if the status of this row is active. If the entry is from active(1) to notInService(2), this object should have default value.")
_CaqIpAceStatus_Type = RowStatus
_CaqIpAceStatus_Object = MibTableColumn
caqIpAceStatus = _CaqIpAceStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 2, 1, 26),
    _CaqIpAceStatus_Type()
)
caqIpAceStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqIpAceStatus.setStatus("current")
if mibBuilder.loadTexts:
    caqIpAceStatus.setDescription("The status of this IP ACE conceptual row entry. This object is used to manage creation, deletion and modification of rows in this table. An entry may not exist in the active state unless all objects in the entry have an appropriate value. Especially, it cannot be in active state unless the caqIpAceMatchedAction object in the entry point to an active entry (i.e its RowStatus object is active(1)) in the caqQosActionSelectTable or caqSecurityActionTable. Once a row becomes active, value in any other column within such row cannot be modified. If this row is the only ACE in an ACL and the value of its caqIpAclName object matches the value of caqClassifierAclName object in any active entry of the caqClassifierTable, removing this entry will also remove the associated entry in the caqClassifierTable. If the value of caqIpAceType in this row is 'systemGenerated', this row cannot be deleted or modified.")


class _CaqIpAceSecurityId_Type(Unsigned32):
    """Custom type caqIpAceSecurityId based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(4, 233),
    )


_CaqIpAceSecurityId_Type.__name__ = "Unsigned32"
_CaqIpAceSecurityId_Object = MibTableColumn
caqIpAceSecurityId = _CaqIpAceSecurityId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 2, 1, 27),
    _CaqIpAceSecurityId_Type()
)
caqIpAceSecurityId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqIpAceSecurityId.setStatus("current")
if mibBuilder.loadTexts:
    caqIpAceSecurityId.setDescription("Indicates the Security Association Identifier of IPv4 ESP packets. The value of this object is ignored whenever the value of caqIpAceProtocolMatchCritial object is not matchSecurityId(6).")


class _CaqIpAceSrcGroup_Type(SnmpAdminString):
    """Custom type caqIpAceSrcGroup based on SnmpAdminString"""
    defaultValue = OctetString("")


_CaqIpAceSrcGroup_Type.__name__ = "SnmpAdminString"
_CaqIpAceSrcGroup_Object = MibTableColumn
caqIpAceSrcGroup = _CaqIpAceSrcGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 2, 1, 28),
    _CaqIpAceSrcGroup_Type()
)
caqIpAceSrcGroup.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqIpAceSrcGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqIpAceSrcGroup.setDescription("Indicates the source group name which the source IP address in the IP packet header belongs to. If this object is configured, the value of caqIpAceProtocolType object in the same row will have the value of 0.")


class _CaqIpAceDestGroup_Type(SnmpAdminString):
    """Custom type caqIpAceDestGroup based on SnmpAdminString"""
    defaultValue = OctetString("")


_CaqIpAceDestGroup_Type.__name__ = "SnmpAdminString"
_CaqIpAceDestGroup_Object = MibTableColumn
caqIpAceDestGroup = _CaqIpAceDestGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 2, 1, 29),
    _CaqIpAceDestGroup_Type()
)
caqIpAceDestGroup.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqIpAceDestGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqIpAceDestGroup.setDescription("Indicates the destination group name which the destination IP address in the IP packet header belongs to. If this object is configured, the value of caqIpAceProtocolType object in the same row will have the value of 0.")


class _CaqIpAceType_Type(Integer32):
    """Custom type caqIpAceType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("configured", 1),
          ("systemGenerated", 2))
    )


_CaqIpAceType_Type.__name__ = "Integer32"
_CaqIpAceType_Object = MibTableColumn
caqIpAceType = _CaqIpAceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 2, 1, 30),
    _CaqIpAceType_Type()
)
caqIpAceType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpAceType.setStatus("current")
if mibBuilder.loadTexts:
    caqIpAceType.setDescription("Indicates the ACE type.")
_CaqIpxAceTable_Object = MibTable
caqIpxAceTable = _CaqIpxAceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 3)
)
if mibBuilder.loadTexts:
    caqIpxAceTable.setStatus("current")
if mibBuilder.loadTexts:
    caqIpxAceTable.setDescription("This table contains a list of IPX ACEs. Each ACE consists of a filter specification and behavior associated with it which describes what action to carry out on packets which match. An ACL is defined as the set of ACEs of the same type (all QoS, or all Security). Within each feature (qos or security), each ACE is named by a combination of an AclName and an ACE index, such that all the ACEs which are named using the same AclName are part of the same ACL. This table is instantiated only if the ipxQos bit or ipxSecurity bit of caqAclCapabilities object is turned on.")
_CaqIpxAceEntry_Object = MibTableRow
caqIpxAceEntry = _CaqIpxAceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 3, 1)
)
caqIpxAceEntry.setIndexNames(
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqIpxAceFeature"),
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqIpxAclName"),
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqIpxAceIndex"),
)
if mibBuilder.loadTexts:
    caqIpxAceEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqIpxAceEntry.setDescription("Each entry of caqIpxAceTable consists of a set of match creteria. For a IPX flow to match an entry, it has to match all the conditions specified in that entry.")


class _CaqIpxAceFeature_Type(Integer32):
    """Custom type caqIpxAceFeature based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("qos", 1),
          ("security", 2))
    )


_CaqIpxAceFeature_Type.__name__ = "Integer32"
_CaqIpxAceFeature_Object = MibTableColumn
caqIpxAceFeature = _CaqIpxAceFeature_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 3, 1, 1),
    _CaqIpxAceFeature_Type()
)
caqIpxAceFeature.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqIpxAceFeature.setStatus("current")
if mibBuilder.loadTexts:
    caqIpxAceFeature.setDescription("Indicates whether this entry is a Qos ACL or Security ACL. ACEs belongs to the same ACL should have the same value for this object.")
_CaqIpxAclName_Type = CaqAclName
_CaqIpxAclName_Object = MibTableColumn
caqIpxAclName = _CaqIpxAclName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 3, 1, 2),
    _CaqIpxAclName_Type()
)
caqIpxAclName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqIpxAclName.setStatus("current")
if mibBuilder.loadTexts:
    caqIpxAclName.setDescription("The name of an ACL. Within a feature (qos or security), this name is unique across all of the ACL tables that identifies the list to which the entry belongs in the device.")


class _CaqIpxAceIndex_Type(Unsigned32):
    """Custom type caqIpxAceIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CaqIpxAceIndex_Type.__name__ = "Unsigned32"
_CaqIpxAceIndex_Object = MibTableColumn
caqIpxAceIndex = _CaqIpxAceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 3, 1, 3),
    _CaqIpxAceIndex_Type()
)
caqIpxAceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqIpxAceIndex.setStatus("current")
if mibBuilder.loadTexts:
    caqIpxAceIndex.setDescription("The index of an IPX ACE within an ACL.")


class _CaqIpxAceMatchedAction_Type(Unsigned32):
    """Custom type caqIpxAceMatchedAction based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CaqIpxAceMatchedAction_Type.__name__ = "Unsigned32"
_CaqIpxAceMatchedAction_Object = MibTableColumn
caqIpxAceMatchedAction = _CaqIpxAceMatchedAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 3, 1, 4),
    _CaqIpxAceMatchedAction_Type()
)
caqIpxAceMatchedAction.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqIpxAceMatchedAction.setStatus("current")
if mibBuilder.loadTexts:
    caqIpxAceMatchedAction.setDescription("Indicates the action to be taken if a packet matches this ACE. If the value of this ACE's caqIpxAceFeature object is: 'qos(1)', then this object contains the index of an active row in caqQosActionSelectTable. If the value of this ACE's caqIpxAceFeature object is: 'security(2)', then this object contains the index of an active row in caqSecurityActionTable.")


class _CaqIpxAceSrcNet_Type(OctetString):
    """Custom type caqIpxAceSrcNet based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
    )
    fixed_length = 4


_CaqIpxAceSrcNet_Type.__name__ = "OctetString"
_CaqIpxAceSrcNet_Object = MibTableColumn
caqIpxAceSrcNet = _CaqIpxAceSrcNet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 3, 1, 5),
    _CaqIpxAceSrcNet_Type()
)
caqIpxAceSrcNet.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqIpxAceSrcNet.setStatus("current")
if mibBuilder.loadTexts:
    caqIpxAceSrcNet.setDescription("Indicates the source network from which the packet is being sent. This is a 32-bits value that uniquely identifies network cable segment in IPX protocol. A network number of 0xFFFFFFFF matches all networks.")


class _CaqIpxAceDestMatchCriteria_Type(Bits):
    """Custom type caqIpxAceDestMatchCriteria based on Bits"""
    defaultBinValue = "0"

    namedValues = NamedValues(
        *(("matchProtocol", 0),
          ("matchIpxDestNet", 1),
          ("matchIpxDestNode", 2),
          ("matchIpxDestNetMask", 3),
          ("matchIpxDestNodeMask", 4))
    )

_CaqIpxAceDestMatchCriteria_Type.__name__ = "Bits"
_CaqIpxAceDestMatchCriteria_Object = MibTableColumn
caqIpxAceDestMatchCriteria = _CaqIpxAceDestMatchCriteria_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 3, 1, 6),
    _CaqIpxAceDestMatchCriteria_Type()
)
caqIpxAceDestMatchCriteria.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqIpxAceDestMatchCriteria.setStatus("current")
if mibBuilder.loadTexts:
    caqIpxAceDestMatchCriteria.setDescription("Indicate which matches to be checked for the destination network of the flow. matchProtocol(0) means that the flow protocol will be matched against the value specified by caqIpxAceProtocolType object in the same row. matchIpxDestNet(1) means that the flow destination network will be matched against the value specified by caqIpxAceDestNet object in the same row. matchIpxDestNode(2) means that the flow destination node will be matched against the value specified by caqIpxAceDestNode object in the same row. If this option bit is on, the matchIpxDestNet(1) bit has to be on also. matchIpxDestNetMask(3) means that the packet's flow destination network will be AND-ed with the value specified by caqIpxAceDestNetMask object in the same row and then compared against the value of caqIpxAceDestNet object. matchIpxDestNodeMask(4) means that the packet's flow destination node will be AND-ed with the value specified by caqIpxAceDestNodeMask object in the same row and then compared against the value of caqIpxAceDestNode object.")


class _CaqIpxAceProtocolType_Type(Unsigned32):
    """Custom type caqIpxAceProtocolType based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CaqIpxAceProtocolType_Type.__name__ = "Unsigned32"
_CaqIpxAceProtocolType_Object = MibTableColumn
caqIpxAceProtocolType = _CaqIpxAceProtocolType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 3, 1, 7),
    _CaqIpxAceProtocolType_Type()
)
caqIpxAceProtocolType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqIpxAceProtocolType.setStatus("current")
if mibBuilder.loadTexts:
    caqIpxAceProtocolType.setReference("RFC 1700, Assigned Numbers.")
if mibBuilder.loadTexts:
    caqIpxAceProtocolType.setDescription("The protocol number field in the IPX header used to indicate the higher layer protocol. It can be any, ncp, netbios, rip, sap or an integer between 0 to 255.")


class _CaqIpxAceDestNet_Type(OctetString):
    """Custom type caqIpxAceDestNet based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
    )
    fixed_length = 4


_CaqIpxAceDestNet_Type.__name__ = "OctetString"
_CaqIpxAceDestNet_Object = MibTableColumn
caqIpxAceDestNet = _CaqIpxAceDestNet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 3, 1, 8),
    _CaqIpxAceDestNet_Type()
)
caqIpxAceDestNet.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqIpxAceDestNet.setStatus("current")
if mibBuilder.loadTexts:
    caqIpxAceDestNet.setDescription("Number of the destination network to which the packet is being sent. This is a 32-bit value that uniquely identifies the IPX network cable segment in IPX protocol. A network number of 0xFFFFFFFF matches all networks. The value of this object is ignored whenever the matchIpxDestNet(1) and matchIpxDestNetMask(3) bits of caqIpxAceDestMatchCriteria object are not on.")


class _CaqIpxAceDestNode_Type(OctetString):
    """Custom type caqIpxAceDestNode based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(6, 6),
    )
    fixed_length = 6


_CaqIpxAceDestNode_Type.__name__ = "OctetString"
_CaqIpxAceDestNode_Object = MibTableColumn
caqIpxAceDestNode = _CaqIpxAceDestNode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 3, 1, 9),
    _CaqIpxAceDestNode_Type()
)
caqIpxAceDestNode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqIpxAceDestNode.setStatus("current")
if mibBuilder.loadTexts:
    caqIpxAceDestNode.setDescription("Node on the destination network to which the packet is being sent. This is a 48 bits value. The value of this object is ignored whenever the matchIpxDestNode(2) and matchIpxDestNodeMask(4) bits of caqIpxAceDestMatchCriteria object are not on.")


class _CaqIpxAceDestNetMask_Type(OctetString):
    """Custom type caqIpxAceDestNetMask based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
    )
    fixed_length = 4


_CaqIpxAceDestNetMask_Type.__name__ = "OctetString"
_CaqIpxAceDestNetMask_Object = MibTableColumn
caqIpxAceDestNetMask = _CaqIpxAceDestNetMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 3, 1, 10),
    _CaqIpxAceDestNetMask_Type()
)
caqIpxAceDestNetMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqIpxAceDestNetMask.setStatus("current")
if mibBuilder.loadTexts:
    caqIpxAceDestNetMask.setDescription("Mask to be applied to the destination net. This is an 32-bit value that has the same format as destination net. The value of this object is ignored whenever the matchIpxDestNetMask(3) bit of caqIpxAceDestMatchCriteria object is not on.")


class _CaqIpxAceDestNodeMask_Type(OctetString):
    """Custom type caqIpxAceDestNodeMask based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(6, 6),
    )
    fixed_length = 6


_CaqIpxAceDestNodeMask_Type.__name__ = "OctetString"
_CaqIpxAceDestNodeMask_Object = MibTableColumn
caqIpxAceDestNodeMask = _CaqIpxAceDestNodeMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 3, 1, 11),
    _CaqIpxAceDestNodeMask_Type()
)
caqIpxAceDestNodeMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqIpxAceDestNodeMask.setStatus("current")
if mibBuilder.loadTexts:
    caqIpxAceDestNodeMask.setDescription("Mask to be applied to the destination node. This is a 48-bit value. The value of this object is ignored whenever the matchIpxDestNodeMask(4) bit of caqIpxAceDestMatchCriteria object is not on.")


class _CaqIpxAceOrderPosition_Type(Unsigned32):
    """Custom type caqIpxAceOrderPosition based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CaqIpxAceOrderPosition_Type.__name__ = "Unsigned32"
_CaqIpxAceOrderPosition_Object = MibTableColumn
caqIpxAceOrderPosition = _CaqIpxAceOrderPosition_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 3, 1, 12),
    _CaqIpxAceOrderPosition_Type()
)
caqIpxAceOrderPosition.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpxAceOrderPosition.setStatus("current")
if mibBuilder.loadTexts:
    caqIpxAceOrderPosition.setDescription("The ordering position of this ACE in the ACL. If this entry is not in active(1) state, this object has value of 0.")


class _CaqIpxAceBeforePosition_Type(Unsigned32):
    """Custom type caqIpxAceBeforePosition based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CaqIpxAceBeforePosition_Type.__name__ = "Unsigned32"
_CaqIpxAceBeforePosition_Object = MibTableColumn
caqIpxAceBeforePosition = _CaqIpxAceBeforePosition_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 3, 1, 13),
    _CaqIpxAceBeforePosition_Type()
)
caqIpxAceBeforePosition.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqIpxAceBeforePosition.setStatus("current")
if mibBuilder.loadTexts:
    caqIpxAceBeforePosition.setDescription("The object is to control the position of an ACE in the ACL. Specifies the order position of a new ACE before an active ACE which is already in the ACL. It means that the new ACE will replace the position of the ACE which the object specifies. For example, if there are 6 ACEs in an ACL, so the positions of those 6 ACEs will be 1, 2, 3, 4, 5, 6. If the user would like to add a new ACE and he specifies 4 to be the value of this object, the old ACEs in positions, 4, 5, 6 will become 5, 6, 7 while the entry containing the new ACE is active. The removing is similar. Be careful, for example, if the user would like to move an ACE whose position is 2 to before the ACE whose position is 5. He put the status of that entry to in-active and the position order will be 1, 2, 3, 4, 5. The old ACEs in positions 3, 4, 5, 6 becomes 2, 3, 4, 5. So, the user has to specify the object to 4, because the ACE in old position 5 has been moved to position 4. If not specified, the default value 0 will be used. And the new ACE is appended to the end of the ACL. 0 will be always returned if the status of this row is active. If the entry is from active(1) to notInService(2), this object should be default value.")
_CaqIpxAceStatus_Type = RowStatus
_CaqIpxAceStatus_Object = MibTableColumn
caqIpxAceStatus = _CaqIpxAceStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 3, 1, 14),
    _CaqIpxAceStatus_Type()
)
caqIpxAceStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqIpxAceStatus.setStatus("current")
if mibBuilder.loadTexts:
    caqIpxAceStatus.setDescription("The status of this IPX ACE conceptual row entry. This object is used to manage creation, deletion and modification of rows in this table. An entry may not exist in the active state unless all objects in the entry have an appropriate value. Especially, it cannot be in active state unless the caqIpxAceMatchedAction object in the entry point to an active entry (i.e its RowStatus object is active(1)) in the caqQosActionSelectTable or caqSecurityActionTable. Once a row becomes active, value in any other column within such row cannot be modified. If this row is the only ACE in an ACL and the value of its caqIpxAclName object matches the value of caqClassifierAclName object in any active entry of the caqClassifierTable, removing this entry will also remove the associated entry in the caqClassifierTable.")
_CaqMacAceTable_Object = MibTable
caqMacAceTable = _CaqMacAceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 4)
)
if mibBuilder.loadTexts:
    caqMacAceTable.setStatus("current")
if mibBuilder.loadTexts:
    caqMacAceTable.setDescription("This table contains a list of MAC ACEs. Each ACE consists of a filter specification and behavior associated with it which describes what action to carry out on packets which match. An ACL is defined as the set of ACEs of the same type (all QoS, or all Security). Within a feature (qos or security), each ACE is named by a combination of an AclName and an ACE index, such that all the ACEs which are named using the same AclName are part of the same ACL. This table is instantiated only if the macQos bit or macSecurity bit of caqAclCapabilities object is turned on.")
_CaqMacAceEntry_Object = MibTableRow
caqMacAceEntry = _CaqMacAceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 4, 1)
)
caqMacAceEntry.setIndexNames(
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqMacAceFeature"),
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqMacAclName"),
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqMacAceIndex"),
)
if mibBuilder.loadTexts:
    caqMacAceEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqMacAceEntry.setDescription("Each entry of caqMacAceTable consist of a set of match criteria. For a layer 2 flow to match an entry, it has to match all the conditions specified in that entry.")


class _CaqMacAceFeature_Type(Integer32):
    """Custom type caqMacAceFeature based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("qos", 1),
          ("security", 2))
    )


_CaqMacAceFeature_Type.__name__ = "Integer32"
_CaqMacAceFeature_Object = MibTableColumn
caqMacAceFeature = _CaqMacAceFeature_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 4, 1, 1),
    _CaqMacAceFeature_Type()
)
caqMacAceFeature.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqMacAceFeature.setStatus("current")
if mibBuilder.loadTexts:
    caqMacAceFeature.setDescription("Indicates whether this entry is a Qos ACL or Security ACL.")
_CaqMacAclName_Type = CaqAclName
_CaqMacAclName_Object = MibTableColumn
caqMacAclName = _CaqMacAclName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 4, 1, 2),
    _CaqMacAclName_Type()
)
caqMacAclName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqMacAclName.setStatus("current")
if mibBuilder.loadTexts:
    caqMacAclName.setDescription("The name of an ACL. Within a feature (qos or security), this name is unique across all the ACL tables that identifies the list to which the entry belongs in the device.")


class _CaqMacAceIndex_Type(Unsigned32):
    """Custom type caqMacAceIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CaqMacAceIndex_Type.__name__ = "Unsigned32"
_CaqMacAceIndex_Object = MibTableColumn
caqMacAceIndex = _CaqMacAceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 4, 1, 3),
    _CaqMacAceIndex_Type()
)
caqMacAceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqMacAceIndex.setStatus("current")
if mibBuilder.loadTexts:
    caqMacAceIndex.setDescription("The index of an Mac ACE within an ACL.")


class _CaqMacAceMatchedAction_Type(Unsigned32):
    """Custom type caqMacAceMatchedAction based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CaqMacAceMatchedAction_Type.__name__ = "Unsigned32"
_CaqMacAceMatchedAction_Object = MibTableColumn
caqMacAceMatchedAction = _CaqMacAceMatchedAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 4, 1, 4),
    _CaqMacAceMatchedAction_Type()
)
caqMacAceMatchedAction.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqMacAceMatchedAction.setStatus("current")
if mibBuilder.loadTexts:
    caqMacAceMatchedAction.setDescription("Indicates the action to be taken if a packet matches this ACE. If the value of this ACE's caqMacAceFeature object is: 'qos(1)', then this object contains the index of an active row in caqQosActionSelectTable. If the value of this ACE's caqMacAceFeature object is: 'security(2)', then this object contains the index of an active row in caqSecurityActionTable.")
_CaqMacAceSrcMac_Type = MacAddress
_CaqMacAceSrcMac_Object = MibTableColumn
caqMacAceSrcMac = _CaqMacAceSrcMac_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 4, 1, 5),
    _CaqMacAceSrcMac_Type()
)
caqMacAceSrcMac.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqMacAceSrcMac.setStatus("current")
if mibBuilder.loadTexts:
    caqMacAceSrcMac.setDescription("Indicates the 48 bits source MAC address. The packet's source address is AND-ed with the value of caqMacAceSrcMacMask and then compared against the value of this object. If this object value is 00-00-00-00-00-00, and the value of caqMacAceSrcMacMask object in the same entry is ff-ff-ff-ff-ff-ff, this entry matches any source Mac address.")
_CaqMacAceSrcMacMask_Type = MacAddress
_CaqMacAceSrcMacMask_Object = MibTableColumn
caqMacAceSrcMacMask = _CaqMacAceSrcMacMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 4, 1, 6),
    _CaqMacAceSrcMacMask_Type()
)
caqMacAceSrcMacMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqMacAceSrcMacMask.setStatus("current")
if mibBuilder.loadTexts:
    caqMacAceSrcMacMask.setDescription("Indicates the 48 bit source MAC address mask.")
_CaqMacAceDestMac_Type = MacAddress
_CaqMacAceDestMac_Object = MibTableColumn
caqMacAceDestMac = _CaqMacAceDestMac_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 4, 1, 7),
    _CaqMacAceDestMac_Type()
)
caqMacAceDestMac.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqMacAceDestMac.setStatus("current")
if mibBuilder.loadTexts:
    caqMacAceDestMac.setDescription("Indicates the 48 bits destination MAC address. The packet's destination address is AND-ed with the value of caqMacAceDestMacMask and then compared against the value of this object. If this object value is 00-00-00-00-00-00, and the value of caqMacAceDestMacMask object in the same entry is ff-ff-ff-ff-ff-ff, this entry matches any destionation Mac address.")
_CaqMacAceDestMacMask_Type = MacAddress
_CaqMacAceDestMacMask_Object = MibTableColumn
caqMacAceDestMacMask = _CaqMacAceDestMacMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 4, 1, 8),
    _CaqMacAceDestMacMask_Type()
)
caqMacAceDestMacMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqMacAceDestMacMask.setStatus("current")
if mibBuilder.loadTexts:
    caqMacAceDestMacMask.setDescription("Indicates the 48 bit destination MAC address mask.")


class _CaqMacAceEthertype_Type(Unsigned32):
    """Custom type caqMacAceEthertype based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CaqMacAceEthertype_Type.__name__ = "Unsigned32"
_CaqMacAceEthertype_Object = MibTableColumn
caqMacAceEthertype = _CaqMacAceEthertype_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 4, 1, 9),
    _CaqMacAceEthertype_Type()
)
caqMacAceEthertype.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqMacAceEthertype.setStatus("current")
if mibBuilder.loadTexts:
    caqMacAceEthertype.setReference("RFC 1700, Assigned Numbers.")
if mibBuilder.loadTexts:
    caqMacAceEthertype.setDescription("This 16-bit hexadecimal number indicates the matched Ethernet type. 0x0000 means any Ethernet type will be matched.")


class _CaqMacAceOrderPosition_Type(Unsigned32):
    """Custom type caqMacAceOrderPosition based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CaqMacAceOrderPosition_Type.__name__ = "Unsigned32"
_CaqMacAceOrderPosition_Object = MibTableColumn
caqMacAceOrderPosition = _CaqMacAceOrderPosition_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 4, 1, 10),
    _CaqMacAceOrderPosition_Type()
)
caqMacAceOrderPosition.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqMacAceOrderPosition.setStatus("current")
if mibBuilder.loadTexts:
    caqMacAceOrderPosition.setDescription("The ordering position of this ACE in the ACL. If this entry is not in active(1) state, this object has value of 0.")


class _CaqMacAceBeforePosition_Type(Unsigned32):
    """Custom type caqMacAceBeforePosition based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CaqMacAceBeforePosition_Type.__name__ = "Unsigned32"
_CaqMacAceBeforePosition_Object = MibTableColumn
caqMacAceBeforePosition = _CaqMacAceBeforePosition_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 4, 1, 11),
    _CaqMacAceBeforePosition_Type()
)
caqMacAceBeforePosition.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqMacAceBeforePosition.setStatus("current")
if mibBuilder.loadTexts:
    caqMacAceBeforePosition.setDescription("The object is to control the position of an ACE in the ACL. Specifies the order position of a new ACE before a ACE which is already in the ACL. It means that the new ACE will replace the position of the ACE which the object specifies. For example, if there are 6 ACEs in an ACL, so the positions of those 6 ACEs will be 1, 2, 3, 4, 5, 6. If the user would like to add a new ACE and he specifies 4 to be the value of this object, the old ACEs in positions, 4, 5, 6 will become 5, 6, 7 while the entry containing the new ACE is active. The removing is similar. Be careful, for example, if the user would like to move an ACE whose position is 2 to before the ACE whose position is 5. He put the status of that entry to in-active and the position order will be 1, 2, 3, 4, 5. The old ACEs in positions 3, 4, 5, 6 becomes 2, 3, 4, 5. So, the user has to specify the object to 4, because the ACE in old position 5 has been moved to position 4. If not specified, the default value 0 will be used. And the new ACE is appended to the end of the ACL. 0 will be always returned if the status of this row is active. If the entry is from active to notInService, this object should has default value.")
_CaqMacAceStatus_Type = RowStatus
_CaqMacAceStatus_Object = MibTableColumn
caqMacAceStatus = _CaqMacAceStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 4, 1, 12),
    _CaqMacAceStatus_Type()
)
caqMacAceStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqMacAceStatus.setStatus("current")
if mibBuilder.loadTexts:
    caqMacAceStatus.setDescription("The status of this MAC ACE conceptual row entry. This object is used to manage creation, deletion and modification of rows in this table. An entry may not exist in the active state unless all objects in the entry have an appropriate value. Especially, it cannot be in active state unless the caqMacAceMatchedAction object in the entry point to an active entry (i.e its RowStatus object is active(1)) in the caqQosActionSelectTable or caqSecurityActionTable. Once a row becomes active, value in any other column within such row cannot be modified. If this row is the only ACE in an ACL and the value of its caqMacAclName object matches the value of caqClassifierAclName object in any active entry of the caqClassifierTable, removing this entry will also remove the associated entry in the caqClassifierTable.")


class _CaqMacAceMatchCriteria_Type(Bits):
    """Custom type caqMacAceMatchCriteria based on Bits"""
    defaultBinValue = "0"

    namedValues = NamedValues(
        *(("matchCos", 0),
          ("matchVlan", 1))
    )

_CaqMacAceMatchCriteria_Type.__name__ = "Bits"
_CaqMacAceMatchCriteria_Object = MibTableColumn
caqMacAceMatchCriteria = _CaqMacAceMatchCriteria_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 4, 1, 13),
    _CaqMacAceMatchCriteria_Type()
)
caqMacAceMatchCriteria.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqMacAceMatchCriteria.setStatus("current")
if mibBuilder.loadTexts:
    caqMacAceMatchCriteria.setDescription("Indicates which field in the packet header to be matched. matchCos(0) means that the packet Cos value will be matched against the value specified by caqMacAceCos object in the same row. matchVlan(1) means that the packet VLAN value will be matched against the value specified by caqMacAceVlan object in the same row.")
_CaqMacAceCos_Type = QosLayer2Cos
_CaqMacAceCos_Object = MibTableColumn
caqMacAceCos = _CaqMacAceCos_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 4, 1, 14),
    _CaqMacAceCos_Type()
)
caqMacAceCos.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqMacAceCos.setStatus("current")
if mibBuilder.loadTexts:
    caqMacAceCos.setDescription("Indicates the packet Cos value to be matched. The value of this object is ignored whenever the matchCos(0) bit of caqMacAceMatchCriteria object is not on.")
_CaqMacAceVlan_Type = VlanIndex
_CaqMacAceVlan_Object = MibTableColumn
caqMacAceVlan = _CaqMacAceVlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 4, 1, 15),
    _CaqMacAceVlan_Type()
)
caqMacAceVlan.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqMacAceVlan.setStatus("current")
if mibBuilder.loadTexts:
    caqMacAceVlan.setDescription("Indicates the packet VLAN number to be matched. The value of this object is ignored whenever the matchVlan(1) bit of caqMacAceMatchCriteria object is not on.")


class _CaqFlowPolicingCpb_Type(Bits):
    """Custom type caqFlowPolicingCpb based on Bits"""
    namedValues = NamedValues(
        *(("microFlow", 0),
          ("aggregate", 1))
    )

_CaqFlowPolicingCpb_Type.__name__ = "Bits"
_CaqFlowPolicingCpb_Object = MibScalar
caqFlowPolicingCpb = _CaqFlowPolicingCpb_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 5),
    _CaqFlowPolicingCpb_Type()
)
caqFlowPolicingCpb.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqFlowPolicingCpb.setStatus("current")
if mibBuilder.loadTexts:
    caqFlowPolicingCpb.setDescription("Indicates the flow policing capability of the device. microFlow(0) indicates that microflow can be policed. aggregate(1) indicates that aggregate flow can be policed.")
_CaqQosActionSelectTable_Object = MibTable
caqQosActionSelectTable = _CaqQosActionSelectTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 6)
)
if mibBuilder.loadTexts:
    caqQosActionSelectTable.setStatus("current")
if mibBuilder.loadTexts:
    caqQosActionSelectTable.setDescription("This table describes the actions of ACEs. Once an ACE is matched, it follows its MatchedAction object to an entry of this table to get an action for the matching ACE. An action includes policer information as well as an DSCP associated with trust state information of the matching ACE.")
_CaqQosActionSelectEntry_Object = MibTableRow
caqQosActionSelectEntry = _CaqQosActionSelectEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 6, 1)
)
caqQosActionSelectEntry.setIndexNames(
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqQosActionSelectIndex"),
)
if mibBuilder.loadTexts:
    caqQosActionSelectEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqQosActionSelectEntry.setDescription("An entry of an ACE action. It links to the entries of caqFlowPolicerTable with caqQosActionSelectMicroflow, caqQosActionSelectAggregate objects.")


class _CaqQosActionSelectIndex_Type(Unsigned32):
    """Custom type caqQosActionSelectIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CaqQosActionSelectIndex_Type.__name__ = "Unsigned32"
_CaqQosActionSelectIndex_Object = MibTableColumn
caqQosActionSelectIndex = _CaqQosActionSelectIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 6, 1, 1),
    _CaqQosActionSelectIndex_Type()
)
caqQosActionSelectIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqQosActionSelectIndex.setStatus("current")
if mibBuilder.loadTexts:
    caqQosActionSelectIndex.setDescription("The index of this table for indicating an ACE Action for QoS.")


class _CaqQosActionSelectTrust_Type(Integer32):
    """Custom type caqQosActionSelectTrust based on Integer32"""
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
        *(("noTrust", 1),
          ("trustCos", 2),
          ("trustIpPrec", 3),
          ("trustDscp", 4))
    )


_CaqQosActionSelectTrust_Type.__name__ = "Integer32"
_CaqQosActionSelectTrust_Object = MibTableColumn
caqQosActionSelectTrust = _CaqQosActionSelectTrust_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 6, 1, 2),
    _CaqQosActionSelectTrust_Type()
)
caqQosActionSelectTrust.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqQosActionSelectTrust.setStatus("current")
if mibBuilder.loadTexts:
    caqQosActionSelectTrust.setDescription("Determines if the packets matching the ACE should be trusted or if a specific DSCP should be assigned to it. If trustCos(2) is specified, the final DSCP value should refer to caqCosToDscpDscp object in caqCosToDscpTable to transfer layer 2 CoS value to DSCP value. If trustIpPrec(3) is specified, the final DSCP value should refer to caqIpPrecToDscpDscp object in caqIpPrecToDscpTable to transfer IP Precedence value to DSCP value. If trustDscp(4) is specified, the final DSCP value is the one which packets carry. If noTrust(1) is specified, the final DSCP value will have the value of caqQosActionSelectDscp object. That is, if an instance of this object is noTrust(1), the caqQosActionSelectStatus object can not become 'active(1)' until a value has been assigned to the corresponding instance of caqQosActionSelectDscp.")
_CaqQosActionSelectDscp_Type = Dscp
_CaqQosActionSelectDscp_Object = MibTableColumn
caqQosActionSelectDscp = _CaqQosActionSelectDscp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 6, 1, 4),
    _CaqQosActionSelectDscp_Type()
)
caqQosActionSelectDscp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqQosActionSelectDscp.setStatus("current")
if mibBuilder.loadTexts:
    caqQosActionSelectDscp.setDescription("This object is only instantiated when the caqQosActionSelectTrust object in the same entry has been set to noTrust(1).")
_CaqQosActionSelectMicroflow_Type = CaqPolicerNameOrEmpty
_CaqQosActionSelectMicroflow_Object = MibTableColumn
caqQosActionSelectMicroflow = _CaqQosActionSelectMicroflow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 6, 1, 5),
    _CaqQosActionSelectMicroflow_Type()
)
caqQosActionSelectMicroflow.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqQosActionSelectMicroflow.setStatus("current")
if mibBuilder.loadTexts:
    caqQosActionSelectMicroflow.setDescription("Indicates a policer name. The value of this object either matches the value of caqFlowPolicerName object of an active entry in caqFlowPolicerTable or has an empty string value. The ACE uses this object to link to a policer flow entry. If there is no microflow policer defined for the ACE pointed to this entry, this object should be an empty string. If the microflow(0) bit of caqFlowPolicingCpb object is turned off, this object should also be an empty string. Otherwise it should match the value of caqFlowPolicerName of an entry in the caqFlowPolicerTable which has its RowStatus value to be active(1) and the type of the policer should be microflow(1).")
_CaqQosActionSelectAggregate_Type = CaqPolicerNameOrEmpty
_CaqQosActionSelectAggregate_Object = MibTableColumn
caqQosActionSelectAggregate = _CaqQosActionSelectAggregate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 6, 1, 6),
    _CaqQosActionSelectAggregate_Type()
)
caqQosActionSelectAggregate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqQosActionSelectAggregate.setStatus("current")
if mibBuilder.loadTexts:
    caqQosActionSelectAggregate.setDescription("Indicates a policer name. The value of this object either matches the value of caqFlowPolicerName object of an active entry in caqFlowPolicerTable or has an empty string value. The ACE uses this object to link to a policer flow entry. If there is no aggregate policer defined for the ACE pointed to this entry, this object should be an empty string. If the aggregate(1) bit of caqFlowPolicingCpb object is turned off, this object should also be an an empty string. Otherwise it should match the value of caqFlowPolicerName of an entry in the caqFlowPolicerTable which has its RowStatus value to be active(1) and the type of the policer should be aggregate(2).")
_CaqQosActionSelectStatus_Type = RowStatus
_CaqQosActionSelectStatus_Object = MibTableColumn
caqQosActionSelectStatus = _CaqQosActionSelectStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 6, 1, 7),
    _CaqQosActionSelectStatus_Type()
)
caqQosActionSelectStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqQosActionSelectStatus.setStatus("current")
if mibBuilder.loadTexts:
    caqQosActionSelectStatus.setDescription("The status of this Qos Action Select conceptual row entry. This object is used to manage creation, deletion and modification of rows in this table. An entry may not exist in the active state unless all objects in the entry have an appropriate value. Once a row becomes active, value in any other column within such row cannot be modified. If this row is pointed to by an active entry in the ACL tables, this object cannot be changed from active(1) to any other value.")
_CaqFlowPolicerExcessRateSupport_Type = TruthValue
_CaqFlowPolicerExcessRateSupport_Object = MibScalar
caqFlowPolicerExcessRateSupport = _CaqFlowPolicerExcessRateSupport_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 7),
    _CaqFlowPolicerExcessRateSupport_Type()
)
caqFlowPolicerExcessRateSupport.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqFlowPolicerExcessRateSupport.setStatus("current")
if mibBuilder.loadTexts:
    caqFlowPolicerExcessRateSupport.setDescription("Indicates whether the device supports excess rate configuration.")
_CaqFlowPolicerTable_Object = MibTable
caqFlowPolicerTable = _CaqFlowPolicerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 8)
)
if mibBuilder.loadTexts:
    caqFlowPolicerTable.setStatus("current")
if mibBuilder.loadTexts:
    caqFlowPolicerTable.setDescription("This table defines the flow policing rules. A flow policing rule comprises a rate, burst size and drop-or-mark indication.")
_CaqFlowPolicerEntry_Object = MibTableRow
caqFlowPolicerEntry = _CaqFlowPolicerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 8, 1)
)
caqFlowPolicerEntry.setIndexNames(
    (1, "CISCO-CATOS-ACL-QOS-MIB", "caqFlowPolicerName"),
)
if mibBuilder.loadTexts:
    caqFlowPolicerEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqFlowPolicerEntry.setDescription("The attributes defining a flow policing rule.")
_CaqFlowPolicerName_Type = CaqPolicerName
_CaqFlowPolicerName_Object = MibTableColumn
caqFlowPolicerName = _CaqFlowPolicerName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 8, 1, 1),
    _CaqFlowPolicerName_Type()
)
caqFlowPolicerName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqFlowPolicerName.setStatus("current")
if mibBuilder.loadTexts:
    caqFlowPolicerName.setDescription("The name of a policer. This name has to be unique to identify a microflow or an aggregate policer in the device.")


class _CaqFlowPolicerType_Type(Integer32):
    """Custom type caqFlowPolicerType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("microflow", 1),
          ("aggregate", 2))
    )


_CaqFlowPolicerType_Type.__name__ = "Integer32"
_CaqFlowPolicerType_Object = MibTableColumn
caqFlowPolicerType = _CaqFlowPolicerType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 8, 1, 2),
    _CaqFlowPolicerType_Type()
)
caqFlowPolicerType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqFlowPolicerType.setStatus("current")
if mibBuilder.loadTexts:
    caqFlowPolicerType.setDescription("The type of this policer.")


class _CaqFlowPolicerNormalRateRequest_Type(Integer32):
    """Custom type caqFlowPolicerNormalRateRequest based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(32, 8000000),
    )


_CaqFlowPolicerNormalRateRequest_Type.__name__ = "Integer32"
_CaqFlowPolicerNormalRateRequest_Object = MibTableColumn
caqFlowPolicerNormalRateRequest = _CaqFlowPolicerNormalRateRequest_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 8, 1, 3),
    _CaqFlowPolicerNormalRateRequest_Type()
)
caqFlowPolicerNormalRateRequest.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqFlowPolicerNormalRateRequest.setStatus("current")
if mibBuilder.loadTexts:
    caqFlowPolicerNormalRateRequest.setUnits("kbps")
if mibBuilder.loadTexts:
    caqFlowPolicerNormalRateRequest.setDescription("The requested average rate of the flow. The base unit of this object is 1 kilo-bits per second. 0 may be specified for a rate which causes all packets to be out-of-profile. Out-of-profile indicates that a packet causes the committed access rate of the packet's flow to be exceeded. Committed access rate is the bandwidth that has been committed to a specific flow or group of flows. The committed rate can be enforced by policing or by shaping.")
_CaqFlowPolicerNormalRateGrant_Type = Integer32
_CaqFlowPolicerNormalRateGrant_Object = MibTableColumn
caqFlowPolicerNormalRateGrant = _CaqFlowPolicerNormalRateGrant_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 8, 1, 4),
    _CaqFlowPolicerNormalRateGrant_Type()
)
caqFlowPolicerNormalRateGrant.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqFlowPolicerNormalRateGrant.setStatus("current")
if mibBuilder.loadTexts:
    caqFlowPolicerNormalRateGrant.setUnits("kbps")
if mibBuilder.loadTexts:
    caqFlowPolicerNormalRateGrant.setDescription("The granted average rate of the flow. The base unit of this object is 1 kilo-bits per second. If the status of this row is not active, the value of this object will be the same as caqFlowPolicerNormalRateRequest's value. If the QoS function is enabled and the policy source is from local configuration, this MIB object is from the runtime hardware information. Due to hardware granularity, the granted value may not be the same as the value specified by caqFlowPolicerNormalRateRequest object. It will be the closest value to the requested one that the hardware can support.")


class _CaqFlowPolicerNormalRateAction_Type(Integer32):
    """Custom type caqFlowPolicerNormalRateAction based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("drop", 1),
          ("policedDscp", 2))
    )


_CaqFlowPolicerNormalRateAction_Type.__name__ = "Integer32"
_CaqFlowPolicerNormalRateAction_Object = MibTableColumn
caqFlowPolicerNormalRateAction = _CaqFlowPolicerNormalRateAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 8, 1, 5),
    _CaqFlowPolicerNormalRateAction_Type()
)
caqFlowPolicerNormalRateAction.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqFlowPolicerNormalRateAction.setStatus("current")
if mibBuilder.loadTexts:
    caqFlowPolicerNormalRateAction.setDescription("The action for those normal rate out-of-profile packets. The action is to drop the packets or mark down its DSCP to the value of caqDscpMappingNRPolicedDscp defined in caqDscpMappingTable. If the caqFlowPolicerExcessRateSupport is true(1), this object cannot be set to drop(1). Setting the value of caqFlowPolicerExcessRateRequest object equal to the value of caqFlowPolicerNormalRateRequest object together with setting the value of caqFlowPolicerExcessRateAction object to drop(1) will effectively drop the packet at normal rate.")


class _CaqFlowPolicerExcessRateRequest_Type(Integer32):
    """Custom type caqFlowPolicerExcessRateRequest based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(32, 8000000),
    )


_CaqFlowPolicerExcessRateRequest_Type.__name__ = "Integer32"
_CaqFlowPolicerExcessRateRequest_Object = MibTableColumn
caqFlowPolicerExcessRateRequest = _CaqFlowPolicerExcessRateRequest_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 8, 1, 6),
    _CaqFlowPolicerExcessRateRequest_Type()
)
caqFlowPolicerExcessRateRequest.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqFlowPolicerExcessRateRequest.setStatus("current")
if mibBuilder.loadTexts:
    caqFlowPolicerExcessRateRequest.setUnits("kbps")
if mibBuilder.loadTexts:
    caqFlowPolicerExcessRateRequest.setDescription("The requested excess rate of the flow. The base unit of this object is 1 kilo-bits per second. 0 may be specified for a rate which causes all packets to be out-of-profile. Out-of-profile indicates that a packet causes the committed access rate of the packet's flow to be exceeded. Committed access rate is the bandwidth that has been committed to a specific flow or group of flows. The committed rate can be enforced by policing or by shaping. If the caqFlowPolicerExcessRateSupport is false(2), this object cannot be instantiated.")
_CaqFlowPolicerExcessRateGrant_Type = Integer32
_CaqFlowPolicerExcessRateGrant_Object = MibTableColumn
caqFlowPolicerExcessRateGrant = _CaqFlowPolicerExcessRateGrant_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 8, 1, 7),
    _CaqFlowPolicerExcessRateGrant_Type()
)
caqFlowPolicerExcessRateGrant.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqFlowPolicerExcessRateGrant.setStatus("current")
if mibBuilder.loadTexts:
    caqFlowPolicerExcessRateGrant.setUnits("kbps")
if mibBuilder.loadTexts:
    caqFlowPolicerExcessRateGrant.setDescription("The granted excess rate of the flow. The base unit of this object is 1 kilo-bits per second. If the status of this row is not active, the value of this object will be the same as caqFlowPolicerExcessRateRequest's value. If the QoS function is enabled and the policy source is from local configuration, this MIB object is from the runtime hardware information. Due to hardware granularity, the granted value may not be the same as the value specified by caqFlowPolicerExcessRateRequest object. It will be the closest value to the requested one that the hardware can support. If the caqFlowPolicerExcessRateSupport is false(2), this object cannot be instantiated.")


class _CaqFlowPolicerExcessRateAction_Type(Integer32):
    """Custom type caqFlowPolicerExcessRateAction based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("drop", 1),
          ("policedDscp", 2))
    )


_CaqFlowPolicerExcessRateAction_Type.__name__ = "Integer32"
_CaqFlowPolicerExcessRateAction_Object = MibTableColumn
caqFlowPolicerExcessRateAction = _CaqFlowPolicerExcessRateAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 8, 1, 8),
    _CaqFlowPolicerExcessRateAction_Type()
)
caqFlowPolicerExcessRateAction.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqFlowPolicerExcessRateAction.setStatus("current")
if mibBuilder.loadTexts:
    caqFlowPolicerExcessRateAction.setDescription("The action for those excess rate out-of-profile packets. The action is to drop the packets or mark down its DSCP value to value of caqDscpMappingERPolicedDscp defined in caqDscpMappingTable. If the caqFlowPolicerExcessRateSupport is false(2), this object cannot be instantiated.")


class _CaqFlowPolicerBurstSizeRequest_Type(Integer32):
    """Custom type caqFlowPolicerBurstSizeRequest based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32000),
    )


_CaqFlowPolicerBurstSizeRequest_Type.__name__ = "Integer32"
_CaqFlowPolicerBurstSizeRequest_Object = MibTableColumn
caqFlowPolicerBurstSizeRequest = _CaqFlowPolicerBurstSizeRequest_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 8, 1, 9),
    _CaqFlowPolicerBurstSizeRequest_Type()
)
caqFlowPolicerBurstSizeRequest.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqFlowPolicerBurstSizeRequest.setStatus("current")
if mibBuilder.loadTexts:
    caqFlowPolicerBurstSizeRequest.setUnits("kilo-bits")
if mibBuilder.loadTexts:
    caqFlowPolicerBurstSizeRequest.setDescription("The requested burst rate of the flow. The base unit of this object is 1 kilo-bits.")
_CaqFlowPolicerBurstSizeGrant_Type = Integer32
_CaqFlowPolicerBurstSizeGrant_Object = MibTableColumn
caqFlowPolicerBurstSizeGrant = _CaqFlowPolicerBurstSizeGrant_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 8, 1, 10),
    _CaqFlowPolicerBurstSizeGrant_Type()
)
caqFlowPolicerBurstSizeGrant.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqFlowPolicerBurstSizeGrant.setStatus("current")
if mibBuilder.loadTexts:
    caqFlowPolicerBurstSizeGrant.setUnits("kilo-bits")
if mibBuilder.loadTexts:
    caqFlowPolicerBurstSizeGrant.setDescription("The granted burst rate of the flow. The base unit of this object is 1 kilo-bits. If the status of this row is not active, the value of this object will be the same as caqFlowPolicerBurstSizeRequest's value. If the QoS function is enabled and the policy source is from local configuration, this MIB object is from the runtime hardware information. Due to hardware granularity, the granted value may not be the same as the value specified by caqFlowPolicerBurstSizeRequest object. It will be the closest value to the requested one that the hardware can support.")
_CaqFlowPolicerStatus_Type = RowStatus
_CaqFlowPolicerStatus_Object = MibTableColumn
caqFlowPolicerStatus = _CaqFlowPolicerStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 8, 1, 11),
    _CaqFlowPolicerStatus_Type()
)
caqFlowPolicerStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqFlowPolicerStatus.setStatus("current")
if mibBuilder.loadTexts:
    caqFlowPolicerStatus.setDescription("The status of this flow policer conceptual row entry. This object is used to manage creation, deletion and modification of rows in this table. An entry may not exist in the active state unless all objects in the entry have an appropriate value. Once a row becomes active, value in any other column within such row cannot be modified. If this row is pointed to by an active entry in the caqQosActionSelectTable, this object cannot be changed from active(1) to any other value.")


class _CaqFlowPolicerExcessBurstRequest_Type(Unsigned32):
    """Custom type caqFlowPolicerExcessBurstRequest based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32000),
    )


_CaqFlowPolicerExcessBurstRequest_Type.__name__ = "Unsigned32"
_CaqFlowPolicerExcessBurstRequest_Object = MibTableColumn
caqFlowPolicerExcessBurstRequest = _CaqFlowPolicerExcessBurstRequest_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 8, 1, 12),
    _CaqFlowPolicerExcessBurstRequest_Type()
)
caqFlowPolicerExcessBurstRequest.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqFlowPolicerExcessBurstRequest.setStatus("current")
if mibBuilder.loadTexts:
    caqFlowPolicerExcessBurstRequest.setUnits("kilo-bits")
if mibBuilder.loadTexts:
    caqFlowPolicerExcessBurstRequest.setDescription("The requested excess burst size of the flow. If the caqFlowPolicerExcessBurstSupport is false(2), this object cannot be instantiated.")


class _CaqFlowPolicerExcessBurstGrant_Type(Unsigned32):
    """Custom type caqFlowPolicerExcessBurstGrant based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32000),
    )


_CaqFlowPolicerExcessBurstGrant_Type.__name__ = "Unsigned32"
_CaqFlowPolicerExcessBurstGrant_Object = MibTableColumn
caqFlowPolicerExcessBurstGrant = _CaqFlowPolicerExcessBurstGrant_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 8, 1, 13),
    _CaqFlowPolicerExcessBurstGrant_Type()
)
caqFlowPolicerExcessBurstGrant.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqFlowPolicerExcessBurstGrant.setStatus("current")
if mibBuilder.loadTexts:
    caqFlowPolicerExcessBurstGrant.setUnits("kilo-bits")
if mibBuilder.loadTexts:
    caqFlowPolicerExcessBurstGrant.setDescription("The granted excess burst size of the flow. If the status of this row is not active, the value of this object will be the same as caqFlowPolicerExcessBurstRequest's value. If the QoS function is enabled and the policy source is from local configuration, this MIB object is from the runtime hardware information. Due to hardware granularity, the granted value may not be the same as the value specified by caqFlowPolicerExcessBurstRequest object. It will be the closest value to the requested one that the hardware can support. If the caqFlowPolicerExcessBurstSupport is false(2), this object cannot be instantiated.")
_CaqSecurityActionTable_Object = MibTable
caqSecurityActionTable = _CaqSecurityActionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 9)
)
if mibBuilder.loadTexts:
    caqSecurityActionTable.setStatus("current")
if mibBuilder.loadTexts:
    caqSecurityActionTable.setDescription("This table describes the actions of Security ACEs. Once an ACE is matched and it can go through an entry of this table to find the Security action.")
_CaqSecurityActionEntry_Object = MibTableRow
caqSecurityActionEntry = _CaqSecurityActionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 9, 1)
)
caqSecurityActionEntry.setIndexNames(
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqSecurityActionIndex"),
)
if mibBuilder.loadTexts:
    caqSecurityActionEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqSecurityActionEntry.setDescription("An entry of a Security ACE action. It provides the action for for the traffic matching Security ACEs.")


class _CaqSecurityActionIndex_Type(Unsigned32):
    """Custom type caqSecurityActionIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CaqSecurityActionIndex_Type.__name__ = "Unsigned32"
_CaqSecurityActionIndex_Object = MibTableColumn
caqSecurityActionIndex = _CaqSecurityActionIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 9, 1, 1),
    _CaqSecurityActionIndex_Type()
)
caqSecurityActionIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqSecurityActionIndex.setStatus("current")
if mibBuilder.loadTexts:
    caqSecurityActionIndex.setDescription("The index of this table for indicating a Security ACE action entry.")


class _CaqSecurityAction_Type(Integer32):
    """Custom type caqSecurityAction based on Integer32"""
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
        *(("permit", 1),
          ("deny", 2),
          ("redirect", 3),
          ("redirectWithAdj", 4),
          ("denyWithLog", 5),
          ("denyArpInspection", 6),
          ("denyArpInspWithLog", 7),
          ("permitArpInspection", 8),
          ("include", 9))
    )


_CaqSecurityAction_Type.__name__ = "Integer32"
_CaqSecurityAction_Object = MibTableColumn
caqSecurityAction = _CaqSecurityAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 9, 1, 2),
    _CaqSecurityAction_Type()
)
caqSecurityAction.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqSecurityAction.setStatus("current")
if mibBuilder.loadTexts:
    caqSecurityAction.setDescription("Determines the action that the device will take if the traffic matches the ACE. If permit(1) is specified, the matched traffic will be allowed through the device. If deny(2) is specified, the matched traffic will be blocked and dropped. If redirect(3) is specified, the matched traffic will be redirected to physical port(s) which should be configured in the caqSecurityRedirectPortList object. Redirect means taking packet coming in and putting it out of port(s) as is. If redirectWithAdj(4) is specified, the matched traffic will be redirected to the VLAN configured in the adjacency entry denoted by caqSecurityAdjIndex. If denyWithLog(5) is specified, the matched traffic will be blocked, dropped and logged. If denyArpInspection(6) is specified, the matched ARP traffic will be blocked and dropped. If denyArpInspWithLog(7) is specified, the matched ARP traffic will be blocked, dropped and logged. If permitArpInspection(8) is specified, the matched ARP traffic will be allowed through the device. if include(9) is specified, the matched trafic will be regulated according to the downloaded ACE type denoted by caqSecurityDownloadedAceFeature object.")


class _CaqSecurityRedirectPortList_Type(OctetString):
    """Custom type caqSecurityRedirectPortList based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CaqSecurityRedirectPortList_Type.__name__ = "OctetString"
_CaqSecurityRedirectPortList_Object = MibTableColumn
caqSecurityRedirectPortList = _CaqSecurityRedirectPortList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 9, 1, 3),
    _CaqSecurityRedirectPortList_Type()
)
caqSecurityRedirectPortList.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqSecurityRedirectPortList.setStatus("deprecated")
if mibBuilder.loadTexts:
    caqSecurityRedirectPortList.setDescription("Indicates the set of physical port(s) that matched traffic is redirected to. Each octet within the value of this object specifies a set of eight ports, with the first octet specifying ports 1 through 8, the second octet specifying ports 9 through 16, etc. Within each octet, the most significant bit represents the lowest numbered port, and the least significant bit represents the highest numbered port. Thus, each port is represented by a single bit within the value of this object. If that bit has a value of '1' then that port is included in the set of redirect ports; the port is not included if its bit has a value of '0'. The value of this object is ignored whenever the value of caqSecurityAction object in the same row is not redirect(3).")


class _CaqSecurityCapture_Type(TruthValue):
    """Custom type caqSecurityCapture based on TruthValue"""
    defaultValue = 2


_CaqSecurityCapture_Type.__name__ = "TruthValue"
_CaqSecurityCapture_Object = MibTableColumn
caqSecurityCapture = _CaqSecurityCapture_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 9, 1, 4),
    _CaqSecurityCapture_Type()
)
caqSecurityCapture.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqSecurityCapture.setStatus("current")
if mibBuilder.loadTexts:
    caqSecurityCapture.setDescription("Indicates whether the matched traffic is to be captured. Capture means the packet is not only switched normally but also a copy of the switched packet is transmitted on the capture port(s). Traffic which is dropped cannot be captured; only traffic that is forwarded to its appropriate destination, can also be forwarded to a capture port. Redirected traffic cannot be captured. Packets are only output on a capture port if they are on a VLAN which is carried on that port. To capture traffic from many vlans, the capture port(s) should be a trunk carrying the required vlans. The capturing destination port(s) should be configured in caqSecurityAclCaptureIfTable.")
_CaqSecurityActionStatus_Type = RowStatus
_CaqSecurityActionStatus_Object = MibTableColumn
caqSecurityActionStatus = _CaqSecurityActionStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 9, 1, 5),
    _CaqSecurityActionStatus_Type()
)
caqSecurityActionStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqSecurityActionStatus.setStatus("current")
if mibBuilder.loadTexts:
    caqSecurityActionStatus.setDescription("The status of this Security ACE action conceptual row entry. This object is used to manage creation, deletion and modification of rows in this table. An entry may not exist in the active state unless all objects in the entry have appropriate value. If the value of caqSecurityAction object in the same row is redirectWithAdj(4), user must use the value of the index object of an active entry in caqAdjacencyTable to configure the caqSecurityAdjIndex object. Once a row becomes active, value in any other column within such row cannot be modified. If this row is pointed to by an active entry in the ACL tables, this object cannot be changed from active(1) to any other value.")


class _CaqSecurityAdjIndex_Type(Unsigned32):
    """Custom type caqSecurityAdjIndex based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CaqSecurityAdjIndex_Type.__name__ = "Unsigned32"
_CaqSecurityAdjIndex_Object = MibTableColumn
caqSecurityAdjIndex = _CaqSecurityAdjIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 9, 1, 6),
    _CaqSecurityAdjIndex_Type()
)
caqSecurityAdjIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqSecurityAdjIndex.setStatus("current")
if mibBuilder.loadTexts:
    caqSecurityAdjIndex.setDescription("Indicates the index of an active adjacency entry in caqAdjacencyTable. The value of this object is ignored whenever the value of caqSecurityAction object in the same row is not redirectWithAdj(4).")


class _CaqSecurityArpMacAddress_Type(MacAddress):
    """Custom type caqSecurityArpMacAddress based on MacAddress"""
    defaultHexValue = "FFFFFFFFFFFF"


_CaqSecurityArpMacAddress_Type.__name__ = "MacAddress"
_CaqSecurityArpMacAddress_Object = MibTableColumn
caqSecurityArpMacAddress = _CaqSecurityArpMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 9, 1, 7),
    _CaqSecurityArpMacAddress_Type()
)
caqSecurityArpMacAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqSecurityArpMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    caqSecurityArpMacAddress.setDescription("Indicates the 48 bits Mac address used in ARP packet. The value of this object is ignored whenever the value of caqSecurityAction object in the same row is not one of the following values denyArpInspection(6), denyArpInspWithLog(7) and permitArpInspection(8).")


class _CaqSecurityRedirect2kPortList_Type(OctetString):
    """Custom type caqSecurityRedirect2kPortList based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 256),
    )


_CaqSecurityRedirect2kPortList_Type.__name__ = "OctetString"
_CaqSecurityRedirect2kPortList_Object = MibTableColumn
caqSecurityRedirect2kPortList = _CaqSecurityRedirect2kPortList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 9, 1, 8),
    _CaqSecurityRedirect2kPortList_Type()
)
caqSecurityRedirect2kPortList.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqSecurityRedirect2kPortList.setStatus("current")
if mibBuilder.loadTexts:
    caqSecurityRedirect2kPortList.setDescription("Indicates the set of physical port(s) that matched traffic is redirected to. Each octet within the value of this object specifies a set of eight ports, with the first octet specifying ports 1 through 8, the second octet specifying ports 9 through 16, etc. Within each octet, the most significant bit represents the lowest numbered port, and the least significant bit represents the highest numbered port. Thus, each port is represented by a single bit within the value of this object. If that bit has a value of '1' then that port is included in the set of redirect ports; the port is not included if its bit has a value of '0'. The value of this object is ignored whenever the value of caqSecurityAction object in the same row is not redirect(3). This object can accommodate up to 2048 ports. A port number is the value of dot1dBasePort for the port in the BRIDGE-MIB (RFC 1493).")


class _CaqSecurityDownloadedAceFeature_Type(Integer32):
    """Custom type caqSecurityDownloadedAceFeature based on Integer32"""
    defaultValue = 1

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
        *(("notApplicable", 1),
          ("dot1x", 2),
          ("macAuth", 3),
          ("webAuth", 4),
          ("eou", 5),
          ("ipPhone", 6))
    )


_CaqSecurityDownloadedAceFeature_Type.__name__ = "Integer32"
_CaqSecurityDownloadedAceFeature_Object = MibTableColumn
caqSecurityDownloadedAceFeature = _CaqSecurityDownloadedAceFeature_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 9, 1, 9),
    _CaqSecurityDownloadedAceFeature_Type()
)
caqSecurityDownloadedAceFeature.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqSecurityDownloadedAceFeature.setStatus("current")
if mibBuilder.loadTexts:
    caqSecurityDownloadedAceFeature.setDescription("Indicates the feature type of the downloaded ACE. 'notApplicable' indicates that this security action entry is not applied to any downloaded ACE. 'dot1x' indicates that this security action entry is applied to downloaded ACE for 802.1x feature. 'macAuth' indicates that this security action entry is applied to downloaded ACE for Mac Authentication Bypass feature. 'webAuth' indicates that this security action entry is applied to downloaded ACE for Web-Proxy Authentication feature. 'eou' indicates that this security action entry is applied to downloaded ACE for Extensible Authentication Protocol over UDP (EOU) feature. 'ipPhone' indicates that this security action entry is applied to downloaded ACE for IP Phone feature. The value of this object is 'notApplicable' whenever the value of caqSecurityAction object in the same row is not 'include'. When an entry of this table is created with 'include' value specified for caqSecurityAction, 'notApplicable' cannot be used for this object value.")
_CaqSecurityAclCaptureIfTable_Object = MibTable
caqSecurityAclCaptureIfTable = _CaqSecurityAclCaptureIfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 10)
)
if mibBuilder.loadTexts:
    caqSecurityAclCaptureIfTable.setStatus("current")
if mibBuilder.loadTexts:
    caqSecurityAclCaptureIfTable.setDescription("This table contains all the physical ports which are capable of being capture interfaces on which captured packets are output.")
_CaqSecurityAclCaptureIfEntry_Object = MibTableRow
caqSecurityAclCaptureIfEntry = _CaqSecurityAclCaptureIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 10, 1)
)
caqSecurityAclCaptureIfEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    caqSecurityAclCaptureIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqSecurityAclCaptureIfEntry.setDescription("The index of this table is the ifIndex value of a physical port which is capable of being a capture interface on which captured packets are output.")


class _CaqSecurityAclCaptureEnable_Type(TruthValue):
    """Custom type caqSecurityAclCaptureEnable based on TruthValue"""
    defaultValue = 2


_CaqSecurityAclCaptureEnable_Type.__name__ = "TruthValue"
_CaqSecurityAclCaptureEnable_Object = MibTableColumn
caqSecurityAclCaptureEnable = _CaqSecurityAclCaptureEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 10, 1, 1),
    _CaqSecurityAclCaptureEnable_Type()
)
caqSecurityAclCaptureEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqSecurityAclCaptureEnable.setStatus("current")
if mibBuilder.loadTexts:
    caqSecurityAclCaptureEnable.setDescription("An interface can be a destination of captured traffic which matched any Security ACL. This object is to specify whether to enable or disable this interface as a destination of captured traffic.")
_CaqFlowPolicerExcessBurstSupport_Type = TruthValue
_CaqFlowPolicerExcessBurstSupport_Object = MibScalar
caqFlowPolicerExcessBurstSupport = _CaqFlowPolicerExcessBurstSupport_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 11),
    _CaqFlowPolicerExcessBurstSupport_Type()
)
caqFlowPolicerExcessBurstSupport.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqFlowPolicerExcessBurstSupport.setStatus("current")
if mibBuilder.loadTexts:
    caqFlowPolicerExcessBurstSupport.setDescription("Indicates whether the device supports excess burst size configuration.")


class _CaqSecurityRateLimitFeatures_Type(Bits):
    """Custom type caqSecurityRateLimitFeatures based on Bits"""
    namedValues = NamedValues(
        *(("arpInspection", 0),
          ("dot1xDHCP", 1),
          ("dhcpSnooping", 2))
    )

_CaqSecurityRateLimitFeatures_Type.__name__ = "Bits"
_CaqSecurityRateLimitFeatures_Object = MibScalar
caqSecurityRateLimitFeatures = _CaqSecurityRateLimitFeatures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 12),
    _CaqSecurityRateLimitFeatures_Type()
)
caqSecurityRateLimitFeatures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqSecurityRateLimitFeatures.setStatus("current")
if mibBuilder.loadTexts:
    caqSecurityRateLimitFeatures.setDescription("Indicates the features which implement rate limit on their traffic flows using the rate limit value denoted by caqSecurityAclRateLimit object. This rate limit value is shared among all features denoted by this object.")
_CaqSecurityAclRateLimit_Type = Unsigned32
_CaqSecurityAclRateLimit_Object = MibScalar
caqSecurityAclRateLimit = _CaqSecurityAclRateLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 13),
    _CaqSecurityAclRateLimit_Type()
)
caqSecurityAclRateLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqSecurityAclRateLimit.setStatus("current")
if mibBuilder.loadTexts:
    caqSecurityAclRateLimit.setUnits("packet per second")
if mibBuilder.loadTexts:
    caqSecurityAclRateLimit.setDescription("Indicates the maximum rate of all traffic flows subjected to rate limiting imposed by all features denoted by caqSecurityRateLimitFeatures object.")
_CaqQosDefaultActionTable_Object = MibTable
caqQosDefaultActionTable = _CaqQosDefaultActionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 14)
)
if mibBuilder.loadTexts:
    caqQosDefaultActionTable.setStatus("current")
if mibBuilder.loadTexts:
    caqQosDefaultActionTable.setDescription("This table contains the QoS default action taken by the device for traffic which is not matched by a specific QoS ACE.")
_CaqQosDefaultActionEntry_Object = MibTableRow
caqQosDefaultActionEntry = _CaqQosDefaultActionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 14, 1)
)
caqQosDefaultActionEntry.setIndexNames(
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqQosTrafficDirection"),
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqQosTrafficType"),
)
if mibBuilder.loadTexts:
    caqQosDefaultActionEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqQosDefaultActionEntry.setDescription("The entries in this table are corresponding to the type of traffic as well as its direction and contain the default DSCP value, trust state and policers information. The number of entry in this table depends on what type of traffic supported by the device.")
_CaqQosTrafficDirection_Type = CaqDirection
_CaqQosTrafficDirection_Object = MibTableColumn
caqQosTrafficDirection = _CaqQosTrafficDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 14, 1, 1),
    _CaqQosTrafficDirection_Type()
)
caqQosTrafficDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqQosTrafficDirection.setStatus("current")
if mibBuilder.loadTexts:
    caqQosTrafficDirection.setDescription("Indicates whether this row's parameters are to be applied for ingress or for egress traffic.")


class _CaqQosTrafficType_Type(Integer32):
    """Custom type caqQosTrafficType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("mac", 1),
          ("ip", 2),
          ("ipx", 3))
    )


_CaqQosTrafficType_Type.__name__ = "Integer32"
_CaqQosTrafficType_Object = MibTableColumn
caqQosTrafficType = _CaqQosTrafficType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 14, 1, 2),
    _CaqQosTrafficType_Type()
)
caqQosTrafficType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqQosTrafficType.setStatus("current")
if mibBuilder.loadTexts:
    caqQosTrafficType.setDescription("Indicates whether this row's parameters are to be applied for Ethernet, IP or IPX traffic.")


class _CaqQosDefaultTrustState_Type(Integer32):
    """Custom type caqQosDefaultTrustState based on Integer32"""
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
        *(("noTrust", 1),
          ("trustCos", 2),
          ("trustIpPrec", 3),
          ("trustDscp", 4))
    )


_CaqQosDefaultTrustState_Type.__name__ = "Integer32"
_CaqQosDefaultTrustState_Object = MibTableColumn
caqQosDefaultTrustState = _CaqQosDefaultTrustState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 14, 1, 3),
    _CaqQosDefaultTrustState_Type()
)
caqQosDefaultTrustState.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqQosDefaultTrustState.setStatus("current")
if mibBuilder.loadTexts:
    caqQosDefaultTrustState.setDescription("Indicates the default assigned trust state. If trustCos(2) is specified, the default DSCP value of an unmatched packet should refer to caqCosToDscpDscp object in caqCosToDscpTable to transfer layer 2 CoS value to DSCP value. If trustIpPrec(3) is specified, the default DSCP value of an unmatched packet should refer to caqIpPrecToDscpDscp object in caqIpPrecToDscpTable to transfer IP Precedence value to DSCP value. If trustDscp(4) is specified, the default DSCP value of an unmatched packet is the one which packets carry. If noTrust(1) is specified, the default DSCP value of an unmatched packet will have the value of caqQosDefaultDscp object.")
_CaqQosDefaultDscp_Type = Dscp
_CaqQosDefaultDscp_Object = MibTableColumn
caqQosDefaultDscp = _CaqQosDefaultDscp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 14, 1, 4),
    _CaqQosDefaultDscp_Type()
)
caqQosDefaultDscp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqQosDefaultDscp.setStatus("current")
if mibBuilder.loadTexts:
    caqQosDefaultDscp.setDescription("This object is only instantiated when the caqQosDefaultTrust object in the same entry has been set to noTrust(1).")
_CaqQosDefaultMicroflow_Type = CaqPolicerNameOrEmpty
_CaqQosDefaultMicroflow_Object = MibTableColumn
caqQosDefaultMicroflow = _CaqQosDefaultMicroflow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 14, 1, 5),
    _CaqQosDefaultMicroflow_Type()
)
caqQosDefaultMicroflow.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqQosDefaultMicroflow.setStatus("current")
if mibBuilder.loadTexts:
    caqQosDefaultMicroflow.setDescription("Indicates a microflow policer name. The value of this object either matches the value of caqFlowPolicerName object of an active entry in caqFlowPolicerTable or has an empty string value. If there is no default microflow policer defined for unmatched traffic, this object should be an empty string. If the microflow(0) bit of caqFlowPolicingCpb object is turned off, this object should also be an empty string. Otherwise it should match the value of caqFlowPolicerName of an entry in the caqFlowPolicerTable which has its RowStatus value to be active(1) and the type of the policer should be microflow(1).")
_CaqQosDefaultAggregate_Type = CaqPolicerNameOrEmpty
_CaqQosDefaultAggregate_Object = MibTableColumn
caqQosDefaultAggregate = _CaqQosDefaultAggregate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 14, 1, 6),
    _CaqQosDefaultAggregate_Type()
)
caqQosDefaultAggregate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqQosDefaultAggregate.setStatus("current")
if mibBuilder.loadTexts:
    caqQosDefaultAggregate.setDescription("Indicates an aggregate policer name. The value of this object either matches the value of caqFlowPolicerName object of an active entry in caqFlowPolicerTable or has an empty string value. If there is no default aggregate policer defined for unmatched traffic, this object should be an empty string. If the aggregate(1) bit of caqFlowPolicingCpb object is turned off, this object should also be an an empty string. Otherwise it should match the value of caqFlowPolicerName of an entry in the caqFlowPolicerTable which has its RowStatus value to be active(1) and the type of the policer should be aggregate(2).")


class _CaqAclFeatureCpb_Type(Bits):
    """Custom type caqAclFeatureCpb based on Bits"""
    namedValues = NamedValues(
        *(("vlanAclHitCount", 0),
          ("portAclHitCount", 1))
    )

_CaqAclFeatureCpb_Type.__name__ = "Bits"
_CaqAclFeatureCpb_Object = MibScalar
caqAclFeatureCpb = _CaqAclFeatureCpb_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 3, 15),
    _CaqAclFeatureCpb_Type()
)
caqAclFeatureCpb.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqAclFeatureCpb.setStatus("current")
if mibBuilder.loadTexts:
    caqAclFeatureCpb.setDescription("Indicates the set of features that the device supports related to ACLs configured in the device. vlanAclHitCount(0) indicates that the device supports ACL hit count feature for ACLs attached to VLAN interfaces. portAclHitCount(1) indicates that the device supports ACL hit count feature for ACLs attached to physical interfaces.")
_CaqQosStatsObjects_ObjectIdentity = ObjectIdentity
caqQosStatsObjects = _CaqQosStatsObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4)
)
_CaqL3PacketsDropByPolicer_Type = Counter64
_CaqL3PacketsDropByPolicer_Object = MibScalar
caqL3PacketsDropByPolicer = _CaqL3PacketsDropByPolicer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 1),
    _CaqL3PacketsDropByPolicer_Type()
)
caqL3PacketsDropByPolicer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqL3PacketsDropByPolicer.setStatus("current")
if mibBuilder.loadTexts:
    caqL3PacketsDropByPolicer.setDescription("Indicates the number of Layer 3 packets dropped due to policing.")
_CaqTosChangedIpPackets_Type = Counter64
_CaqTosChangedIpPackets_Object = MibScalar
caqTosChangedIpPackets = _CaqTosChangedIpPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 2),
    _CaqTosChangedIpPackets_Type()
)
caqTosChangedIpPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqTosChangedIpPackets.setStatus("current")
if mibBuilder.loadTexts:
    caqTosChangedIpPackets.setDescription("Indicates the number of IP packets have the Tos value changed.")
_CaqCosChangedIpPackets_Type = Counter64
_CaqCosChangedIpPackets_Object = MibScalar
caqCosChangedIpPackets = _CaqCosChangedIpPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 3),
    _CaqCosChangedIpPackets_Type()
)
caqCosChangedIpPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqCosChangedIpPackets.setStatus("current")
if mibBuilder.loadTexts:
    caqCosChangedIpPackets.setDescription("Indicates the number of IP packets have the Cos value changed.")
_CaqCosChangedNonIpPackets_Type = Counter64
_CaqCosChangedNonIpPackets_Object = MibScalar
caqCosChangedNonIpPackets = _CaqCosChangedNonIpPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 4),
    _CaqCosChangedNonIpPackets_Type()
)
caqCosChangedNonIpPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqCosChangedNonIpPackets.setStatus("current")
if mibBuilder.loadTexts:
    caqCosChangedNonIpPackets.setDescription("Indicates the number of non IP packets have the Cos value changed.")
_CaqPortStatsTable_Object = MibTable
caqPortStatsTable = _CaqPortStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 5)
)
if mibBuilder.loadTexts:
    caqPortStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    caqPortStatsTable.setDescription("A table containing QoS statistics counters per physical interface.")
_CaqPortStatsEntry_Object = MibTableRow
caqPortStatsEntry = _CaqPortStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 5, 1)
)
caqPortStatsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqPortStatsDirection"),
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqPortStatsQueueNumber"),
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqPortStatsThresholdNumber"),
)
if mibBuilder.loadTexts:
    caqPortStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqPortStatsEntry.setDescription("An entry contains QoS statistics maintained by the switching engine.")
_CaqPortStatsDirection_Type = CaqDirection
_CaqPortStatsDirection_Object = MibTableColumn
caqPortStatsDirection = _CaqPortStatsDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 5, 1, 1),
    _CaqPortStatsDirection_Type()
)
caqPortStatsDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqPortStatsDirection.setStatus("current")
if mibBuilder.loadTexts:
    caqPortStatsDirection.setDescription("Indicates traffic direction of an physical interface.")
_CaqPortStatsQueueNumber_Type = CaqQueueNumber
_CaqPortStatsQueueNumber_Object = MibTableColumn
caqPortStatsQueueNumber = _CaqPortStatsQueueNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 5, 1, 2),
    _CaqPortStatsQueueNumber_Type()
)
caqPortStatsQueueNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqPortStatsQueueNumber.setStatus("current")
if mibBuilder.loadTexts:
    caqPortStatsQueueNumber.setDescription("Indicates the queue number of the interface for which statistics are collected. For example : if the port type of this interface is 1P2Q2T, this object can be 1, 2, 3.")
_CaqPortStatsThresholdNumber_Type = CaqThresholdNumber
_CaqPortStatsThresholdNumber_Object = MibTableColumn
caqPortStatsThresholdNumber = _CaqPortStatsThresholdNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 5, 1, 3),
    _CaqPortStatsThresholdNumber_Type()
)
caqPortStatsThresholdNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqPortStatsThresholdNumber.setStatus("current")
if mibBuilder.loadTexts:
    caqPortStatsThresholdNumber.setDescription("Indicates the threshold number of a queue on the interface for which statistics are collected. For example : if the port type of this interface is 1P2Q2T, this object can be 1, 2.")
_CaqPortStatsDropPkts_Type = Counter64
_CaqPortStatsDropPkts_Object = MibTableColumn
caqPortStatsDropPkts = _CaqPortStatsDropPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 5, 1, 4),
    _CaqPortStatsDropPkts_Type()
)
caqPortStatsDropPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqPortStatsDropPkts.setStatus("current")
if mibBuilder.loadTexts:
    caqPortStatsDropPkts.setDescription("The number of packets have been received then dropped from the interface because they exceeded the threshold value configured at this queue and threshold of this interface.")
_CaqPortStatsDropPktsAveRate_Type = Gauge32
_CaqPortStatsDropPktsAveRate_Object = MibTableColumn
caqPortStatsDropPktsAveRate = _CaqPortStatsDropPktsAveRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 5, 1, 5),
    _CaqPortStatsDropPktsAveRate_Type()
)
caqPortStatsDropPktsAveRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqPortStatsDropPktsAveRate.setStatus("current")
if mibBuilder.loadTexts:
    caqPortStatsDropPktsAveRate.setUnits("packets per second")
if mibBuilder.loadTexts:
    caqPortStatsDropPktsAveRate.setDescription("The five minute linearly-decayed moving average of packets have been received then dropped from the interface because they exceeded the threshold value configured at this queue and threshold of this interface.")
_CaqPortStatsDropPktsPeakRate_Type = Gauge32
_CaqPortStatsDropPktsPeakRate_Object = MibTableColumn
caqPortStatsDropPktsPeakRate = _CaqPortStatsDropPktsPeakRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 5, 1, 6),
    _CaqPortStatsDropPktsPeakRate_Type()
)
caqPortStatsDropPktsPeakRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqPortStatsDropPktsPeakRate.setStatus("current")
if mibBuilder.loadTexts:
    caqPortStatsDropPktsPeakRate.setUnits("packets per second")
if mibBuilder.loadTexts:
    caqPortStatsDropPktsPeakRate.setDescription("The peak rate of packets have been received then dropped from the interface because they exceeded the threshold value configured at this queue and threshold of this interface over the past five minutes.")
_CaqFlowStatsTable_Object = MibTable
caqFlowStatsTable = _CaqFlowStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 6)
)
if mibBuilder.loadTexts:
    caqFlowStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    caqFlowStatsTable.setDescription("A table containing QoS statistics counter per flow.")
_CaqFlowStatsEntry_Object = MibTableRow
caqFlowStatsEntry = _CaqFlowStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 6, 1)
)
if mibBuilder.loadTexts:
    caqFlowStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqFlowStatsEntry.setDescription("An entry contains the number of out of profile packet per flow maintained by the switching engine.")
_CaqFlowStatsOutOfProfilePackets_Type = Counter64
_CaqFlowStatsOutOfProfilePackets_Object = MibTableColumn
caqFlowStatsOutOfProfilePackets = _CaqFlowStatsOutOfProfilePackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 6, 1, 1),
    _CaqFlowStatsOutOfProfilePackets_Type()
)
caqFlowStatsOutOfProfilePackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqFlowStatsOutOfProfilePackets.setStatus("current")
if mibBuilder.loadTexts:
    caqFlowStatsOutOfProfilePackets.setDescription("Indicates the number of out-of-profile packets in this flow.")
_CaqAggPolicerStatsTable_Object = MibTable
caqAggPolicerStatsTable = _CaqAggPolicerStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 7)
)
if mibBuilder.loadTexts:
    caqAggPolicerStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    caqAggPolicerStatsTable.setDescription("A table containing QoS statistics counter per aggregate policer.")
_CaqAggPolicerStatsEntry_Object = MibTableRow
caqAggPolicerStatsEntry = _CaqAggPolicerStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 7, 1)
)
caqAggPolicerStatsEntry.setIndexNames(
    (1, "CISCO-CATOS-ACL-QOS-MIB", "caqAggPolicerName"),
)
if mibBuilder.loadTexts:
    caqAggPolicerStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqAggPolicerStatsEntry.setDescription("An entry contains the number of packet policed and the number of out of profile packets per aggregate policer.")
_CaqAggPolicerName_Type = CaqPolicerName
_CaqAggPolicerName_Object = MibTableColumn
caqAggPolicerName = _CaqAggPolicerName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 7, 1, 1),
    _CaqAggPolicerName_Type()
)
caqAggPolicerName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqAggPolicerName.setStatus("current")
if mibBuilder.loadTexts:
    caqAggPolicerName.setDescription("The name of a policer. This name has to be unique to identify an aggregate policer in the device.")
_CaqAggPolicerPackets_Type = Counter64
_CaqAggPolicerPackets_Object = MibTableColumn
caqAggPolicerPackets = _CaqAggPolicerPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 7, 1, 2),
    _CaqAggPolicerPackets_Type()
)
caqAggPolicerPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqAggPolicerPackets.setStatus("current")
if mibBuilder.loadTexts:
    caqAggPolicerPackets.setDescription("Indicates the number of packets is policed by this aggregate policer. This object is only instantiated if such info is available in the device.")
_CaqAggPolicerNRExceedPackets_Type = Counter64
_CaqAggPolicerNRExceedPackets_Object = MibTableColumn
caqAggPolicerNRExceedPackets = _CaqAggPolicerNRExceedPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 7, 1, 3),
    _CaqAggPolicerNRExceedPackets_Type()
)
caqAggPolicerNRExceedPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqAggPolicerNRExceedPackets.setStatus("current")
if mibBuilder.loadTexts:
    caqAggPolicerNRExceedPackets.setDescription("Indicates the number of packets exceeded the normal rate of this aggregate policer. This object in only instantiated if such info is available in the device.")
_CaqAggPolicerERExceedPackets_Type = Counter64
_CaqAggPolicerERExceedPackets_Object = MibTableColumn
caqAggPolicerERExceedPackets = _CaqAggPolicerERExceedPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 7, 1, 4),
    _CaqAggPolicerERExceedPackets_Type()
)
caqAggPolicerERExceedPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqAggPolicerERExceedPackets.setStatus("current")
if mibBuilder.loadTexts:
    caqAggPolicerERExceedPackets.setDescription("Indicates the number of packets exceeded the excess rate of this policer. This object is only instantiated if such info is available in the device and if excess rate is supported by the device as indicated by caqFlowPolicerExcessRateSupport object.")
_CaqAggPolicerOctets_Type = Counter64
_CaqAggPolicerOctets_Object = MibTableColumn
caqAggPolicerOctets = _CaqAggPolicerOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 7, 1, 5),
    _CaqAggPolicerOctets_Type()
)
caqAggPolicerOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqAggPolicerOctets.setStatus("current")
if mibBuilder.loadTexts:
    caqAggPolicerOctets.setDescription("Indicates the number of octets is policed by this aggregate policer. This object is only instantiated if such info is available in the device.")
_CaqAggPolicerNRExceedOctets_Type = Counter64
_CaqAggPolicerNRExceedOctets_Object = MibTableColumn
caqAggPolicerNRExceedOctets = _CaqAggPolicerNRExceedOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 7, 1, 6),
    _CaqAggPolicerNRExceedOctets_Type()
)
caqAggPolicerNRExceedOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqAggPolicerNRExceedOctets.setStatus("current")
if mibBuilder.loadTexts:
    caqAggPolicerNRExceedOctets.setDescription("Indicates the number of octets exceeded the normal rate of this aggregate policer. This object is only instantiated if such info is available in the device.")
_CaqAggPolicerERExceedOctets_Type = Counter64
_CaqAggPolicerERExceedOctets_Object = MibTableColumn
caqAggPolicerERExceedOctets = _CaqAggPolicerERExceedOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 7, 1, 7),
    _CaqAggPolicerERExceedOctets_Type()
)
caqAggPolicerERExceedOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqAggPolicerERExceedOctets.setStatus("current")
if mibBuilder.loadTexts:
    caqAggPolicerERExceedOctets.setDescription("Indicates the number of octets exceeded the excess rate of this policer. This object is only instantiated if such info is available in the device and if excess rate is supported by the device as indicated by caqFlowPolicerExcessRateSupport object.")
_CaqAggPolicerOctetsRate_Type = CounterBasedGauge64
_CaqAggPolicerOctetsRate_Object = MibTableColumn
caqAggPolicerOctetsRate = _CaqAggPolicerOctetsRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 7, 1, 8),
    _CaqAggPolicerOctetsRate_Type()
)
caqAggPolicerOctetsRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqAggPolicerOctetsRate.setStatus("current")
if mibBuilder.loadTexts:
    caqAggPolicerOctetsRate.setUnits("kbps")
if mibBuilder.loadTexts:
    caqAggPolicerOctetsRate.setDescription("Indicates five minute linearly-decayed moving average of octets policed by this aggregate policer. This object is only instantiated if such info is available in the device.")
_CaqAggPolicerNRExceedOctetsRate_Type = CounterBasedGauge64
_CaqAggPolicerNRExceedOctetsRate_Object = MibTableColumn
caqAggPolicerNRExceedOctetsRate = _CaqAggPolicerNRExceedOctetsRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 7, 1, 9),
    _CaqAggPolicerNRExceedOctetsRate_Type()
)
caqAggPolicerNRExceedOctetsRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqAggPolicerNRExceedOctetsRate.setStatus("current")
if mibBuilder.loadTexts:
    caqAggPolicerNRExceedOctetsRate.setUnits("kbps")
if mibBuilder.loadTexts:
    caqAggPolicerNRExceedOctetsRate.setDescription("Indicates five minute linearly-decayed moving average of octets exceeded the normal rate of this aggregate policer. This object is only instantiated if such info is available in the device.")
_CaqAggPolicerERExceedOctetsRate_Type = CounterBasedGauge64
_CaqAggPolicerERExceedOctetsRate_Object = MibTableColumn
caqAggPolicerERExceedOctetsRate = _CaqAggPolicerERExceedOctetsRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 7, 1, 10),
    _CaqAggPolicerERExceedOctetsRate_Type()
)
caqAggPolicerERExceedOctetsRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqAggPolicerERExceedOctetsRate.setStatus("current")
if mibBuilder.loadTexts:
    caqAggPolicerERExceedOctetsRate.setUnits("kbps")
if mibBuilder.loadTexts:
    caqAggPolicerERExceedOctetsRate.setDescription("Indicates five minute linearly-decayed moving average of octets exceeded the excess rate of this policer. This object is only instantiated if such info is available in the device and if excess rate is supported by the device as indicated by caqFlowPolicerExcessRateSupport object.")
_CaqAggPolicerOctetsPeakRate_Type = CounterBasedGauge64
_CaqAggPolicerOctetsPeakRate_Object = MibTableColumn
caqAggPolicerOctetsPeakRate = _CaqAggPolicerOctetsPeakRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 7, 1, 11),
    _CaqAggPolicerOctetsPeakRate_Type()
)
caqAggPolicerOctetsPeakRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqAggPolicerOctetsPeakRate.setStatus("current")
if mibBuilder.loadTexts:
    caqAggPolicerOctetsPeakRate.setUnits("kbps")
if mibBuilder.loadTexts:
    caqAggPolicerOctetsPeakRate.setDescription("Indicates peak rate of octets is policed by this aggregate policer over the past five minute. This object is only instantiated if such info is available in the device.")
_CaqAggPolicerPacketsRate_Type = CounterBasedGauge64
_CaqAggPolicerPacketsRate_Object = MibTableColumn
caqAggPolicerPacketsRate = _CaqAggPolicerPacketsRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 7, 1, 12),
    _CaqAggPolicerPacketsRate_Type()
)
caqAggPolicerPacketsRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqAggPolicerPacketsRate.setStatus("current")
if mibBuilder.loadTexts:
    caqAggPolicerPacketsRate.setUnits("packets per second")
if mibBuilder.loadTexts:
    caqAggPolicerPacketsRate.setDescription("Indicates five minute linearly-decayed moving average of packets policed by this aggregate policer. This object is only instantiated if such info is available in the device.")
_CaqAggPolicerNRExceedPacketsRate_Type = CounterBasedGauge64
_CaqAggPolicerNRExceedPacketsRate_Object = MibTableColumn
caqAggPolicerNRExceedPacketsRate = _CaqAggPolicerNRExceedPacketsRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 7, 1, 13),
    _CaqAggPolicerNRExceedPacketsRate_Type()
)
caqAggPolicerNRExceedPacketsRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqAggPolicerNRExceedPacketsRate.setStatus("current")
if mibBuilder.loadTexts:
    caqAggPolicerNRExceedPacketsRate.setUnits("packets per second")
if mibBuilder.loadTexts:
    caqAggPolicerNRExceedPacketsRate.setDescription("Indicates five minute linearly-decayed moving average of packets exceeded the normal rate of this aggregate policer. This object is only instantiated if such info is available in the device.")
_CaqAggPolicerERExceedPacketsRate_Type = CounterBasedGauge64
_CaqAggPolicerERExceedPacketsRate_Object = MibTableColumn
caqAggPolicerERExceedPacketsRate = _CaqAggPolicerERExceedPacketsRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 7, 1, 14),
    _CaqAggPolicerERExceedPacketsRate_Type()
)
caqAggPolicerERExceedPacketsRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqAggPolicerERExceedPacketsRate.setStatus("current")
if mibBuilder.loadTexts:
    caqAggPolicerERExceedPacketsRate.setUnits("packets per second")
if mibBuilder.loadTexts:
    caqAggPolicerERExceedPacketsRate.setDescription("Indicates five minute linearly-decayed moving average of packets exceeded the excess rate of this policer. This object is only instantiated if such info is available in the device and if excess rate is supported by the device as indicated by caqFlowPolicerExcessRateSupport object.")
_CaqAggPolicerPacketsPeakRate_Type = CounterBasedGauge64
_CaqAggPolicerPacketsPeakRate_Object = MibTableColumn
caqAggPolicerPacketsPeakRate = _CaqAggPolicerPacketsPeakRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 7, 1, 15),
    _CaqAggPolicerPacketsPeakRate_Type()
)
caqAggPolicerPacketsPeakRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqAggPolicerPacketsPeakRate.setStatus("current")
if mibBuilder.loadTexts:
    caqAggPolicerPacketsPeakRate.setUnits("packets per second")
if mibBuilder.loadTexts:
    caqAggPolicerPacketsPeakRate.setDescription("Indicates peak rate of packets is policed by this aggregate policer over the past five minutes. This object is only instantiated if such info is available in the device.")
_CaqL3PacketsDropByPolicerAveRate_Type = CounterBasedGauge64
_CaqL3PacketsDropByPolicerAveRate_Object = MibScalar
caqL3PacketsDropByPolicerAveRate = _CaqL3PacketsDropByPolicerAveRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 8),
    _CaqL3PacketsDropByPolicerAveRate_Type()
)
caqL3PacketsDropByPolicerAveRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqL3PacketsDropByPolicerAveRate.setStatus("current")
if mibBuilder.loadTexts:
    caqL3PacketsDropByPolicerAveRate.setUnits("packets per second")
if mibBuilder.loadTexts:
    caqL3PacketsDropByPolicerAveRate.setDescription("Indicates five minute linearly-decayed moving average of Layer 3 packets dropped due to policing.")
_CaqL3PacketsDropByPolicerPeakRate_Type = CounterBasedGauge64
_CaqL3PacketsDropByPolicerPeakRate_Object = MibScalar
caqL3PacketsDropByPolicerPeakRate = _CaqL3PacketsDropByPolicerPeakRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 9),
    _CaqL3PacketsDropByPolicerPeakRate_Type()
)
caqL3PacketsDropByPolicerPeakRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqL3PacketsDropByPolicerPeakRate.setStatus("current")
if mibBuilder.loadTexts:
    caqL3PacketsDropByPolicerPeakRate.setUnits("packets per second")
if mibBuilder.loadTexts:
    caqL3PacketsDropByPolicerPeakRate.setDescription("Indicates the peak rate of Layer 3 packets dropped due to policing over the past five minutes.")
_CaqTosChangedIpPacketsAveRate_Type = CounterBasedGauge64
_CaqTosChangedIpPacketsAveRate_Object = MibScalar
caqTosChangedIpPacketsAveRate = _CaqTosChangedIpPacketsAveRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 10),
    _CaqTosChangedIpPacketsAveRate_Type()
)
caqTosChangedIpPacketsAveRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqTosChangedIpPacketsAveRate.setStatus("current")
if mibBuilder.loadTexts:
    caqTosChangedIpPacketsAveRate.setUnits("packets per second")
if mibBuilder.loadTexts:
    caqTosChangedIpPacketsAveRate.setDescription("Indicates five minute linearly-decayed moving average of IP packets have the Tos value change.")
_CaqTosChangedIpPacketsPeakRate_Type = CounterBasedGauge64
_CaqTosChangedIpPacketsPeakRate_Object = MibScalar
caqTosChangedIpPacketsPeakRate = _CaqTosChangedIpPacketsPeakRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 11),
    _CaqTosChangedIpPacketsPeakRate_Type()
)
caqTosChangedIpPacketsPeakRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqTosChangedIpPacketsPeakRate.setStatus("current")
if mibBuilder.loadTexts:
    caqTosChangedIpPacketsPeakRate.setUnits("packets per second")
if mibBuilder.loadTexts:
    caqTosChangedIpPacketsPeakRate.setDescription("Indicates the peak rate of IP packets have the Tos value change over the past five minute.")
_CaqCosChangedIpPacketsAveRate_Type = CounterBasedGauge64
_CaqCosChangedIpPacketsAveRate_Object = MibScalar
caqCosChangedIpPacketsAveRate = _CaqCosChangedIpPacketsAveRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 12),
    _CaqCosChangedIpPacketsAveRate_Type()
)
caqCosChangedIpPacketsAveRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqCosChangedIpPacketsAveRate.setStatus("current")
if mibBuilder.loadTexts:
    caqCosChangedIpPacketsAveRate.setUnits("packets per second")
if mibBuilder.loadTexts:
    caqCosChangedIpPacketsAveRate.setDescription("Indicates five minute linearly-decayed moving average of IP packets have the Cos value change.")
_CaqCosChangedIpPacketsPeakRate_Type = CounterBasedGauge64
_CaqCosChangedIpPacketsPeakRate_Object = MibScalar
caqCosChangedIpPacketsPeakRate = _CaqCosChangedIpPacketsPeakRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 13),
    _CaqCosChangedIpPacketsPeakRate_Type()
)
caqCosChangedIpPacketsPeakRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqCosChangedIpPacketsPeakRate.setStatus("current")
if mibBuilder.loadTexts:
    caqCosChangedIpPacketsPeakRate.setUnits("packets per second")
if mibBuilder.loadTexts:
    caqCosChangedIpPacketsPeakRate.setDescription("Indicates the peak rate of IP packets have the Cos value change over the past five minutes.")
_CaqCosChangedNonIpPacketsAveRate_Type = CounterBasedGauge64
_CaqCosChangedNonIpPacketsAveRate_Object = MibScalar
caqCosChangedNonIpPacketsAveRate = _CaqCosChangedNonIpPacketsAveRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 14),
    _CaqCosChangedNonIpPacketsAveRate_Type()
)
caqCosChangedNonIpPacketsAveRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqCosChangedNonIpPacketsAveRate.setStatus("current")
if mibBuilder.loadTexts:
    caqCosChangedNonIpPacketsAveRate.setUnits("packets per second")
if mibBuilder.loadTexts:
    caqCosChangedNonIpPacketsAveRate.setDescription("Indicates five minute linearly-decayed moving average of non IP packets have the Cos value change.")
_CaqCosChangedNonIpPacketPeakRate_Type = CounterBasedGauge64
_CaqCosChangedNonIpPacketPeakRate_Object = MibScalar
caqCosChangedNonIpPacketPeakRate = _CaqCosChangedNonIpPacketPeakRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 4, 15),
    _CaqCosChangedNonIpPacketPeakRate_Type()
)
caqCosChangedNonIpPacketPeakRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqCosChangedNonIpPacketPeakRate.setStatus("current")
if mibBuilder.loadTexts:
    caqCosChangedNonIpPacketPeakRate.setUnits("packets per second")
if mibBuilder.loadTexts:
    caqCosChangedNonIpPacketPeakRate.setDescription("Indicates the peak rate of non IP packets have the Cos value change over the past five minutes.")
_CaqExtObjects_ObjectIdentity = ObjectIdentity
caqExtObjects = _CaqExtObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 5)
)
_CaqBridgedPolicerTable_Object = MibTable
caqBridgedPolicerTable = _CaqBridgedPolicerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 5, 1)
)
if mibBuilder.loadTexts:
    caqBridgedPolicerTable.setStatus("current")
if mibBuilder.loadTexts:
    caqBridgedPolicerTable.setDescription("This table provides configuration information for each (existing) VLAN on whether or not bridged packets are policed at the microflow level on that VLAN. This configuration is useful in situations in which there are insufficient resources to police bridged packets at the microflow level on all VLANs. This configuration has no effect on aggregate policing.")
_CaqBridgedPolicerEntry_Object = MibTableRow
caqBridgedPolicerEntry = _CaqBridgedPolicerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 5, 1, 1)
)
caqBridgedPolicerEntry.setIndexNames(
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqBridgedFlowVlanIndex"),
)
if mibBuilder.loadTexts:
    caqBridgedPolicerEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqBridgedPolicerEntry.setDescription("A conceptual row in the caqBridgedPolicerTable to control if bridged packets are policed at microflow level on a particular VLAN.")
_CaqBridgedFlowVlanIndex_Type = VlanIndex
_CaqBridgedFlowVlanIndex_Object = MibTableColumn
caqBridgedFlowVlanIndex = _CaqBridgedFlowVlanIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 5, 1, 1, 1),
    _CaqBridgedFlowVlanIndex_Type()
)
caqBridgedFlowVlanIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqBridgedFlowVlanIndex.setStatus("current")
if mibBuilder.loadTexts:
    caqBridgedFlowVlanIndex.setDescription("The VLAN-id of this VLAN.")


class _CaqBridgedFlowEnabled_Type(TruthValue):
    """Custom type caqBridgedFlowEnabled based on TruthValue"""
    defaultValue = 2


_CaqBridgedFlowEnabled_Type.__name__ = "TruthValue"
_CaqBridgedFlowEnabled_Object = MibTableColumn
caqBridgedFlowEnabled = _CaqBridgedFlowEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 5, 1, 1, 2),
    _CaqBridgedFlowEnabled_Type()
)
caqBridgedFlowEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqBridgedFlowEnabled.setStatus("current")
if mibBuilder.loadTexts:
    caqBridgedFlowEnabled.setDescription("Enable or Disable this function. If this objects is set to true, the bridged packets will be policed at microflow level. If it is set to false, bridged packets won't be policed at microflow level. This value has no effect on aggregate policing. The default is false.")
_CaqCosMacVlanRouterTable_Object = MibTable
caqCosMacVlanRouterTable = _CaqCosMacVlanRouterTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 5, 2)
)
if mibBuilder.loadTexts:
    caqCosMacVlanRouterTable.setStatus("current")
if mibBuilder.loadTexts:
    caqCosMacVlanRouterTable.setDescription("This table is used either to assign a Cos value to frames on a specific VLAN and which have a specific destination MAC address and/or to indicate if the configured destination MAC address is of a router. This table is applied only for platform that supports these features.")
_CaqCosMacVlanRouterEntry_Object = MibTableRow
caqCosMacVlanRouterEntry = _CaqCosMacVlanRouterEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 5, 2, 1)
)
caqCosMacVlanRouterEntry.setIndexNames(
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqCosMacAddress"),
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqCosVlanNumber"),
)
if mibBuilder.loadTexts:
    caqCosMacVlanRouterEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqCosMacVlanRouterEntry.setDescription("The Cos value to be assigned to frames on a specific VLAN and which have a specific destination MAC address and/or the configured destination MAC address is of a router.")
_CaqCosMacAddress_Type = MacAddress
_CaqCosMacAddress_Object = MibTableColumn
caqCosMacAddress = _CaqCosMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 5, 2, 1, 1),
    _CaqCosMacAddress_Type()
)
caqCosMacAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqCosMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    caqCosMacAddress.setDescription("Indicates the destination MAC address to match against the flow.")
_CaqCosVlanNumber_Type = VlanIndex
_CaqCosVlanNumber_Object = MibTableColumn
caqCosVlanNumber = _CaqCosVlanNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 5, 2, 1, 2),
    _CaqCosVlanNumber_Type()
)
caqCosVlanNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqCosVlanNumber.setStatus("current")
if mibBuilder.loadTexts:
    caqCosVlanNumber.setDescription("Indicates the VLAN number.")


class _CaqMacAddressCpb_Type(Bits):
    """Custom type caqMacAddressCpb based on Bits"""
    namedValues = NamedValues(
        *(("routerMac", 0),
          ("cosVlanMac", 1))
    )

_CaqMacAddressCpb_Type.__name__ = "Bits"
_CaqMacAddressCpb_Object = MibTableColumn
caqMacAddressCpb = _CaqMacAddressCpb_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 5, 2, 1, 3),
    _CaqMacAddressCpb_Type()
)
caqMacAddressCpb.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqMacAddressCpb.setStatus("current")
if mibBuilder.loadTexts:
    caqMacAddressCpb.setDescription("Indicates the capability of the destination MAC address denoted by caqCosMacAddress object in the same row. routerMac(0) means that it is a router Mac address. cosVlanMac(1) means that a Cos value is assigned to frames on a specific VLAN and which has this MAC address as its destination.")
_CaqCosValue_Type = QosLayer2Cos
_CaqCosValue_Object = MibTableColumn
caqCosValue = _CaqCosValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 5, 2, 1, 4),
    _CaqCosValue_Type()
)
caqCosValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqCosValue.setStatus("current")
if mibBuilder.loadTexts:
    caqCosValue.setDescription("Indicates the Cos value. This object is only instantiated if the cosVlanMac bit in caqMacAddressCpb object is turned on.")
_CaqCosMacVlanRouterStatus_Type = RowStatus
_CaqCosMacVlanRouterStatus_Object = MibTableColumn
caqCosMacVlanRouterStatus = _CaqCosMacVlanRouterStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 5, 2, 1, 5),
    _CaqCosMacVlanRouterStatus_Type()
)
caqCosMacVlanRouterStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqCosMacVlanRouterStatus.setStatus("current")
if mibBuilder.loadTexts:
    caqCosMacVlanRouterStatus.setDescription("The status of this conceptual row entry. This object is used to manage creation, deletion and modification of rows in this table. An entry may not exist in the active state unless all objects in the entry have an appropriate value. Once a row becomes active, value in any other column within such row cannot be modified except by setting caqCosMacVlanRouterStatus to notInService(2) for such row.")
_CaqPbfObjects_ObjectIdentity = ObjectIdentity
caqPbfObjects = _CaqPbfObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 6)
)


class _CaqPbfStatus_Type(Integer32):
    """Custom type caqPbfStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("macAddrOk", 1),
          ("macAddrNotSet", 2),
          ("msfcPresent", 3))
    )


_CaqPbfStatus_Type.__name__ = "Integer32"
_CaqPbfStatus_Object = MibScalar
caqPbfStatus = _CaqPbfStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 6, 1),
    _CaqPbfStatus_Type()
)
caqPbfStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqPbfStatus.setStatus("current")
if mibBuilder.loadTexts:
    caqPbfStatus.setDescription("Indicates the status of policy-based forwarding (PBF) engine. macAddrOk(1) indicates that the MAC address of the PBF engine is set successfully and PBF engine is operational. macAddrNotSet(2) indicates that the MAC address of the PBF engine is not set and PBF engine is not operational. msfcPresent(3) indicates that there is a Multiplayer Switch Feature Card (MSFC) present in the device thus the PBF engine is not operational.")
_CaqPbfMacAddress_Type = MacAddress
_CaqPbfMacAddress_Object = MibScalar
caqPbfMacAddress = _CaqPbfMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 6, 2),
    _CaqPbfMacAddress_Type()
)
caqPbfMacAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqPbfMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    caqPbfMacAddress.setDescription("Indicates the PBF engine MAC address. When the value of caqPbfStatus is msfcPresent(3), this object cannot be configured and its previously configured value is ignored.")
_CaqAdjacencyTable_Object = MibTable
caqAdjacencyTable = _CaqAdjacencyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 6, 3)
)
if mibBuilder.loadTexts:
    caqAdjacencyTable.setStatus("current")
if mibBuilder.loadTexts:
    caqAdjacencyTable.setDescription("This table contains a list of adjacencies to use in policy-based forwarding (PBF). PBF is a feature that makes possible forwarding between two different VLANs without having a router.")
_CaqAdjacencyEntry_Object = MibTableRow
caqAdjacencyEntry = _CaqAdjacencyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 6, 3, 1)
)
caqAdjacencyEntry.setIndexNames(
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqAdjIndex"),
)
if mibBuilder.loadTexts:
    caqAdjacencyEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqAdjacencyEntry.setDescription("An entry defines an adjacency. Each adjacency consists of a destination VLAN, source and destination MAC address as well as adjacency name and MTU configuration.")


class _CaqAdjIndex_Type(Unsigned32):
    """Custom type caqAdjIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CaqAdjIndex_Type.__name__ = "Unsigned32"
_CaqAdjIndex_Object = MibTableColumn
caqAdjIndex = _CaqAdjIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 6, 3, 1, 1),
    _CaqAdjIndex_Type()
)
caqAdjIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqAdjIndex.setStatus("current")
if mibBuilder.loadTexts:
    caqAdjIndex.setDescription("Indicates the index of this adjacency.")
_CaqAdjDstVlanNumber_Type = VlanIndex
_CaqAdjDstVlanNumber_Object = MibTableColumn
caqAdjDstVlanNumber = _CaqAdjDstVlanNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 6, 3, 1, 2),
    _CaqAdjDstVlanNumber_Type()
)
caqAdjDstVlanNumber.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqAdjDstVlanNumber.setStatus("current")
if mibBuilder.loadTexts:
    caqAdjDstVlanNumber.setDescription("Indicates the destination VLAN number of this adjacency.")
_CaqAdjDstMacAddress_Type = MacAddress
_CaqAdjDstMacAddress_Object = MibTableColumn
caqAdjDstMacAddress = _CaqAdjDstMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 6, 3, 1, 3),
    _CaqAdjDstMacAddress_Type()
)
caqAdjDstMacAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqAdjDstMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    caqAdjDstMacAddress.setDescription("Indicates the adjacency destination MAC address.")
_CaqAdjSrcMacAddress_Type = MacAddress
_CaqAdjSrcMacAddress_Object = MibTableColumn
caqAdjSrcMacAddress = _CaqAdjSrcMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 6, 3, 1, 4),
    _CaqAdjSrcMacAddress_Type()
)
caqAdjSrcMacAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqAdjSrcMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    caqAdjSrcMacAddress.setDescription("Indicates the adjacency source MAC address. If this object is not configured, it will contain the MAC address of the PBF engine which is denoted by caqPbfMacAddress object.")
_CaqAdjName_Type = CaqAdjacencyName
_CaqAdjName_Object = MibTableColumn
caqAdjName = _CaqAdjName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 6, 3, 1, 5),
    _CaqAdjName_Type()
)
caqAdjName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqAdjName.setStatus("current")
if mibBuilder.loadTexts:
    caqAdjName.setDescription("Indicates the adjacency name. The adjacency name should be unique among all entries in this table.")


class _CaqAdjMtu_Type(Unsigned32):
    """Custom type caqAdjMtu based on Unsigned32"""
    defaultValue = 9216

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(576, 18190),
    )


_CaqAdjMtu_Type.__name__ = "Unsigned32"
_CaqAdjMtu_Object = MibTableColumn
caqAdjMtu = _CaqAdjMtu_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 6, 3, 1, 6),
    _CaqAdjMtu_Type()
)
caqAdjMtu.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqAdjMtu.setStatus("current")
if mibBuilder.loadTexts:
    caqAdjMtu.setUnits("bytes")
if mibBuilder.loadTexts:
    caqAdjMtu.setDescription("Indicates the adjacency MTU.")
_CaqAdjHitCount_Type = Counter64
_CaqAdjHitCount_Object = MibTableColumn
caqAdjHitCount = _CaqAdjHitCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 6, 3, 1, 7),
    _CaqAdjHitCount_Type()
)
caqAdjHitCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqAdjHitCount.setStatus("current")
if mibBuilder.loadTexts:
    caqAdjHitCount.setDescription("Indicates the number of packets that have matched this adjacency's criteria. The value of this object is cleared when this row is derefenced by entries in caqSecurityActionTable.")
_CaqAdjStatus_Type = RowStatus
_CaqAdjStatus_Object = MibTableColumn
caqAdjStatus = _CaqAdjStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 6, 3, 1, 8),
    _CaqAdjStatus_Type()
)
caqAdjStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caqAdjStatus.setStatus("current")
if mibBuilder.loadTexts:
    caqAdjStatus.setDescription("Indicates the status of this adjacency conceptual entry. This object is used to manage creation, deletion and modification of rows in this table. An entry may not exist in the active state unless all objects in the entry have an appropriate value. Once a row becomes active, value in any other column within such row cannot be modified. This object cannot be changed from active(1) to any other value if the following two conditions are met: - There is an active entry in caqSecurityActionTable with caqSecurityAdjIndex equal to caqAdjIndex. - That entry has caqSecurityAction set to redirectWithAdj(4).")
_CaqLoggingObjects_ObjectIdentity = ObjectIdentity
caqLoggingObjects = _CaqLoggingObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 7)
)


class _CaqAclLogMaxFlow_Type(Unsigned32):
    """Custom type caqAclLogMaxFlow based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(256, 2048),
    )


_CaqAclLogMaxFlow_Type.__name__ = "Unsigned32"
_CaqAclLogMaxFlow_Object = MibScalar
caqAclLogMaxFlow = _CaqAclLogMaxFlow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 7, 1),
    _CaqAclLogMaxFlow_Type()
)
caqAclLogMaxFlow.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqAclLogMaxFlow.setStatus("current")
if mibBuilder.loadTexts:
    caqAclLogMaxFlow.setDescription("Indicates the maximum number of traffic flow will be logged by the device.")


class _CaqAclSecurityLoggingRateLimit_Type(Unsigned32):
    """Custom type caqAclSecurityLoggingRateLimit based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(500, 5000),
    )


_CaqAclSecurityLoggingRateLimit_Type.__name__ = "Unsigned32"
_CaqAclSecurityLoggingRateLimit_Object = MibScalar
caqAclSecurityLoggingRateLimit = _CaqAclSecurityLoggingRateLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 7, 2),
    _CaqAclSecurityLoggingRateLimit_Type()
)
caqAclSecurityLoggingRateLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqAclSecurityLoggingRateLimit.setStatus("current")
if mibBuilder.loadTexts:
    caqAclSecurityLoggingRateLimit.setUnits("packet per second")
if mibBuilder.loadTexts:
    caqAclSecurityLoggingRateLimit.setDescription("Indicates the redirect rate of traffic flow subjected to security ACL logging.")


class _CaqAclRouterAclRateLimit_Type(Unsigned32):
    """Custom type caqAclRouterAclRateLimit based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_CaqAclRouterAclRateLimit_Type.__name__ = "Unsigned32"
_CaqAclRouterAclRateLimit_Object = MibScalar
caqAclRouterAclRateLimit = _CaqAclRouterAclRateLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 7, 3),
    _CaqAclRouterAclRateLimit_Type()
)
caqAclRouterAclRateLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqAclRouterAclRateLimit.setStatus("current")
if mibBuilder.loadTexts:
    caqAclRouterAclRateLimit.setUnits("packet per second")
if mibBuilder.loadTexts:
    caqAclRouterAclRateLimit.setDescription("Indicates the redirect rate of traffic flow subjected to router ACL logging.")
_CaqIpFlowLoggingTable_Object = MibTable
caqIpFlowLoggingTable = _CaqIpFlowLoggingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 7, 4)
)
if mibBuilder.loadTexts:
    caqIpFlowLoggingTable.setStatus("current")
if mibBuilder.loadTexts:
    caqIpFlowLoggingTable.setDescription("This table contains a list of IP flows that describes the IP traffic denied and logged by the device.")
_CaqIpFlowLoggingEntry_Object = MibTableRow
caqIpFlowLoggingEntry = _CaqIpFlowLoggingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 7, 4, 1)
)
caqIpFlowLoggingEntry.setIndexNames(
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqIpFlowLoggingIndex"),
)
if mibBuilder.loadTexts:
    caqIpFlowLoggingEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqIpFlowLoggingEntry.setDescription("An entry describes an IP flow, consisting of a set of data such as source and destination address, source and destination port as well as protocol specific information. To keep the table from overflow, each entry contains a TTL (Time to Live) object. An entry will be removed from this table when its TTL value reaches zero.")


class _CaqIpFlowLoggingIndex_Type(Unsigned32):
    """Custom type caqIpFlowLoggingIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CaqIpFlowLoggingIndex_Type.__name__ = "Unsigned32"
_CaqIpFlowLoggingIndex_Object = MibTableColumn
caqIpFlowLoggingIndex = _CaqIpFlowLoggingIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 7, 4, 1, 1),
    _CaqIpFlowLoggingIndex_Type()
)
caqIpFlowLoggingIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqIpFlowLoggingIndex.setStatus("current")
if mibBuilder.loadTexts:
    caqIpFlowLoggingIndex.setDescription("The index of this table for indicating a logged IP flow.")
_CaqIpFlowVlan_Type = VlanIndex
_CaqIpFlowVlan_Object = MibTableColumn
caqIpFlowVlan = _CaqIpFlowVlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 7, 4, 1, 2),
    _CaqIpFlowVlan_Type()
)
caqIpFlowVlan.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpFlowVlan.setStatus("current")
if mibBuilder.loadTexts:
    caqIpFlowVlan.setDescription("Indicates the VLAN number which this logged IP flow belongs.")
_CaqIpFlowIfIndex_Type = InterfaceIndex
_CaqIpFlowIfIndex_Object = MibTableColumn
caqIpFlowIfIndex = _CaqIpFlowIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 7, 4, 1, 3),
    _CaqIpFlowIfIndex_Type()
)
caqIpFlowIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpFlowIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    caqIpFlowIfIndex.setDescription("Indicates the ifIndex of the interface where this logged IP flow arrived.")


class _CaqIpFlowProtocolType_Type(Unsigned32):
    """Custom type caqIpFlowProtocolType based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CaqIpFlowProtocolType_Type.__name__ = "Unsigned32"
_CaqIpFlowProtocolType_Object = MibTableColumn
caqIpFlowProtocolType = _CaqIpFlowProtocolType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 7, 4, 1, 4),
    _CaqIpFlowProtocolType_Type()
)
caqIpFlowProtocolType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpFlowProtocolType.setStatus("current")
if mibBuilder.loadTexts:
    caqIpFlowProtocolType.setReference("RFC 1700, Assigned Numbers.")
if mibBuilder.loadTexts:
    caqIpFlowProtocolType.setDescription("The protocol number field in the IP header of this logged IP flow as specified in RFC 1700.")
_CaqIpFlowAddrType_Type = InetAddressType
_CaqIpFlowAddrType_Object = MibTableColumn
caqIpFlowAddrType = _CaqIpFlowAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 7, 4, 1, 5),
    _CaqIpFlowAddrType_Type()
)
caqIpFlowAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpFlowAddrType.setStatus("current")
if mibBuilder.loadTexts:
    caqIpFlowAddrType.setDescription("Indicates the address type for addresses specified in caqIpFlowSrcIp and caqIpFlowDestIp of this logged IP flow.")
_CaqIpFlowSrcIp_Type = InetAddress
_CaqIpFlowSrcIp_Object = MibTableColumn
caqIpFlowSrcIp = _CaqIpFlowSrcIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 7, 4, 1, 6),
    _CaqIpFlowSrcIp_Type()
)
caqIpFlowSrcIp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpFlowSrcIp.setStatus("current")
if mibBuilder.loadTexts:
    caqIpFlowSrcIp.setDescription("Indicates the source address of this logged IP flow.")


class _CaqIpFlowSrcPort_Type(Integer32):
    """Custom type caqIpFlowSrcPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, -1),
        ValueRangeConstraint(0, 65535),
    )


_CaqIpFlowSrcPort_Type.__name__ = "Integer32"
_CaqIpFlowSrcPort_Object = MibTableColumn
caqIpFlowSrcPort = _CaqIpFlowSrcPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 7, 4, 1, 7),
    _CaqIpFlowSrcPort_Type()
)
caqIpFlowSrcPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpFlowSrcPort.setStatus("current")
if mibBuilder.loadTexts:
    caqIpFlowSrcPort.setDescription("Indicates the source port number of this logged IP flow when its protocol field is TCP or UDP. The value of this object is -1 if the flow is not UDP or TCP traffic.")
_CaqIpFlowDestIp_Type = InetAddress
_CaqIpFlowDestIp_Object = MibTableColumn
caqIpFlowDestIp = _CaqIpFlowDestIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 7, 4, 1, 8),
    _CaqIpFlowDestIp_Type()
)
caqIpFlowDestIp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpFlowDestIp.setStatus("current")
if mibBuilder.loadTexts:
    caqIpFlowDestIp.setDescription("Indicates the destination address of this logged IP flow.")


class _CaqIpFlowDestPort_Type(Integer32):
    """Custom type caqIpFlowDestPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, -1),
        ValueRangeConstraint(0, 65535),
    )


_CaqIpFlowDestPort_Type.__name__ = "Integer32"
_CaqIpFlowDestPort_Object = MibTableColumn
caqIpFlowDestPort = _CaqIpFlowDestPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 7, 4, 1, 9),
    _CaqIpFlowDestPort_Type()
)
caqIpFlowDestPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpFlowDestPort.setStatus("current")
if mibBuilder.loadTexts:
    caqIpFlowDestPort.setDescription("Indicates the destination port number of this logged IP flow when its protocol field is TCP or UDP. The value of this object is -1 if the flow is not UDP or TCP traffic.")


class _CaqIpFlowIcmpType_Type(Integer32):
    """Custom type caqIpFlowIcmpType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, -1),
        ValueRangeConstraint(0, 255),
    )


_CaqIpFlowIcmpType_Type.__name__ = "Integer32"
_CaqIpFlowIcmpType_Object = MibTableColumn
caqIpFlowIcmpType = _CaqIpFlowIcmpType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 7, 4, 1, 10),
    _CaqIpFlowIcmpType_Type()
)
caqIpFlowIcmpType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpFlowIcmpType.setStatus("current")
if mibBuilder.loadTexts:
    caqIpFlowIcmpType.setDescription("Indicates the message type of ICMP packets. The value of this object is -1 if the flow is not ICMP traffic.")


class _CaqIpFlowIcmpCode_Type(Integer32):
    """Custom type caqIpFlowIcmpCode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, -1),
        ValueRangeConstraint(0, 255),
    )


_CaqIpFlowIcmpCode_Type.__name__ = "Integer32"
_CaqIpFlowIcmpCode_Object = MibTableColumn
caqIpFlowIcmpCode = _CaqIpFlowIcmpCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 7, 4, 1, 11),
    _CaqIpFlowIcmpCode_Type()
)
caqIpFlowIcmpCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpFlowIcmpCode.setStatus("current")
if mibBuilder.loadTexts:
    caqIpFlowIcmpCode.setDescription("Indicates the message code of ICMP packets. The value of this object is -1 if the flow is not ICMP traffic.")


class _CaqIpFlowIgmpType_Type(Integer32):
    """Custom type caqIpFlowIgmpType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, -1),
        ValueRangeConstraint(0, 15),
    )


_CaqIpFlowIgmpType_Type.__name__ = "Integer32"
_CaqIpFlowIgmpType_Object = MibTableColumn
caqIpFlowIgmpType = _CaqIpFlowIgmpType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 7, 4, 1, 12),
    _CaqIpFlowIgmpType_Type()
)
caqIpFlowIgmpType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpFlowIgmpType.setStatus("current")
if mibBuilder.loadTexts:
    caqIpFlowIgmpType.setDescription("Indicates the message type of IGMP packets. The value of this object is -1 if the flow is not IGMP traffic.")


class _CaqIpFlowArpOpcode_Type(Integer32):
    """Custom type caqIpFlowArpOpcode based on Integer32"""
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
          ("request", 2),
          ("reply", 3))
    )


_CaqIpFlowArpOpcode_Type.__name__ = "Integer32"
_CaqIpFlowArpOpcode_Object = MibTableColumn
caqIpFlowArpOpcode = _CaqIpFlowArpOpcode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 7, 4, 1, 13),
    _CaqIpFlowArpOpcode_Type()
)
caqIpFlowArpOpcode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpFlowArpOpcode.setStatus("current")
if mibBuilder.loadTexts:
    caqIpFlowArpOpcode.setDescription("Indicates the ARP opcode value of this ARP flow. If the value of this object is notApplicable(1), this flow is not ARP traffic. If the value of this object is request(2), this flow is ARP request traffic. If the value of this object is reply(3), this flow is ARP reply traffic.")
_CaqIpFlowArpSrcMacAddr_Type = MacAddress
_CaqIpFlowArpSrcMacAddr_Object = MibTableColumn
caqIpFlowArpSrcMacAddr = _CaqIpFlowArpSrcMacAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 7, 4, 1, 14),
    _CaqIpFlowArpSrcMacAddr_Type()
)
caqIpFlowArpSrcMacAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpFlowArpSrcMacAddr.setStatus("current")
if mibBuilder.loadTexts:
    caqIpFlowArpSrcMacAddr.setDescription("Indicates the Ethernet Source Address value of this ARP flow. This object is ignored if the flow is not ARP traffic.")
_CaqIpFlowArpHeaderSrcMacAddr_Type = MacAddress
_CaqIpFlowArpHeaderSrcMacAddr_Object = MibTableColumn
caqIpFlowArpHeaderSrcMacAddr = _CaqIpFlowArpHeaderSrcMacAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 7, 4, 1, 15),
    _CaqIpFlowArpHeaderSrcMacAddr_Type()
)
caqIpFlowArpHeaderSrcMacAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpFlowArpHeaderSrcMacAddr.setStatus("current")
if mibBuilder.loadTexts:
    caqIpFlowArpHeaderSrcMacAddr.setDescription("Indicates the Ethernet Source Address value included in the ARP header of this ARP flow. This object is ignored if the flow is not ARP traffic.")
_CaqIpFlowPacketsCount_Type = Counter32
_CaqIpFlowPacketsCount_Object = MibTableColumn
caqIpFlowPacketsCount = _CaqIpFlowPacketsCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 7, 4, 1, 16),
    _CaqIpFlowPacketsCount_Type()
)
caqIpFlowPacketsCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpFlowPacketsCount.setStatus("current")
if mibBuilder.loadTexts:
    caqIpFlowPacketsCount.setUnits("packets")
if mibBuilder.loadTexts:
    caqIpFlowPacketsCount.setDescription("Indicates the number of packets that belong to this IP flow.")
_CaqIpFlowLoggingTTL_Type = Unsigned32
_CaqIpFlowLoggingTTL_Object = MibTableColumn
caqIpFlowLoggingTTL = _CaqIpFlowLoggingTTL_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 7, 4, 1, 17),
    _CaqIpFlowLoggingTTL_Type()
)
caqIpFlowLoggingTTL.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpFlowLoggingTTL.setStatus("current")
if mibBuilder.loadTexts:
    caqIpFlowLoggingTTL.setUnits("seconds")
if mibBuilder.loadTexts:
    caqIpFlowLoggingTTL.setDescription("Indicates the TTL (Time to Live) of this entry. The entry is removed when its value of this object reaches 0.")


class _CaqIpFlowArpLoggingSource_Type(Integer32):
    """Custom type caqIpFlowArpLoggingSource based on Integer32"""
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
          ("dai", 2),
          ("acl", 3))
    )


_CaqIpFlowArpLoggingSource_Type.__name__ = "Integer32"
_CaqIpFlowArpLoggingSource_Object = MibTableColumn
caqIpFlowArpLoggingSource = _CaqIpFlowArpLoggingSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 7, 4, 1, 18),
    _CaqIpFlowArpLoggingSource_Type()
)
caqIpFlowArpLoggingSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpFlowArpLoggingSource.setStatus("current")
if mibBuilder.loadTexts:
    caqIpFlowArpLoggingSource.setDescription("Indicates the source that triggered the logging of this ARP flow. This object value is 'notApplicable' if the flow is not ARP traffic. 'dai' indicates the logging source is Dynamic Arp Inspection feature. 'acl' indicates the logging source is a configured security access control list (ACL).")
_CaqIpFlowArpAclName_Type = SnmpAdminString
_CaqIpFlowArpAclName_Object = MibTableColumn
caqIpFlowArpAclName = _CaqIpFlowArpAclName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 7, 4, 1, 19),
    _CaqIpFlowArpAclName_Type()
)
caqIpFlowArpAclName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpFlowArpAclName.setStatus("current")
if mibBuilder.loadTexts:
    caqIpFlowArpAclName.setDescription("Indicates the security ACL name which triggered the logging of this ARP flow. This object is ignored if the value of caqIpFlowArpLoggingSource object in the same row is not 'acl'.")
_CaqIpFlowArpAceNumber_Type = Unsigned32
_CaqIpFlowArpAceNumber_Object = MibTableColumn
caqIpFlowArpAceNumber = _CaqIpFlowArpAceNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 7, 4, 1, 20),
    _CaqIpFlowArpAceNumber_Type()
)
caqIpFlowArpAceNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpFlowArpAceNumber.setStatus("current")
if mibBuilder.loadTexts:
    caqIpFlowArpAceNumber.setDescription("Indicates the ACE number within the ACL denoted by caqIpFlowArpAclName object which triggered the logging of this ARP flow. This object is ignored if the value of caqIpFlowArpLoggingSource object in the same row is not 'acl'.")
_CaqArpInspObjects_ObjectIdentity = ObjectIdentity
caqArpInspObjects = _CaqArpInspObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 8)
)


class _CaqAclArpInspMatchMac_Type(Integer32):
    """Custom type caqAclArpInspMatchMac based on Integer32"""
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
        *(("disable", 1),
          ("enable", 2),
          ("drop", 3),
          ("dropAndLog", 4))
    )


_CaqAclArpInspMatchMac_Type.__name__ = "Integer32"
_CaqAclArpInspMatchMac_Object = MibScalar
caqAclArpInspMatchMac = _CaqAclArpInspMatchMac_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 8, 2),
    _CaqAclArpInspMatchMac_Type()
)
caqAclArpInspMatchMac.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqAclArpInspMatchMac.setStatus("current")
if mibBuilder.loadTexts:
    caqAclArpInspMatchMac.setDescription("Indicates whether for ARP packets MAC address matching of ethernet header and the source MAC address specified in ARP header is enabled. It also indicates the action taken when the addresses do not match. If this object value is disable(1), the device will not check for matching of source MAC address in ethernet header with the sender MAC address in ARP header for ARP packets. If this object value is enable(2), the device will check for matching of source MAC address in ethernet header with the sender MAC address in ARP header for ARP packets. A syslog message is generated if the MAC addresses check fails. If this object value is drop(3), the device will check for MAC addresses matching and ARP packets whose MAC addresses do not match will be dropped. If this object value is dropAndLog(4), the device will check for MAC addresses matching and ARP packets whose MAC addresses do not match will be dropped and logged into caqIpFlowLoggingTable.")


class _CaqAclArpInspAddrValidation_Type(Integer32):
    """Custom type caqAclArpInspAddrValidation based on Integer32"""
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
        *(("disable", 1),
          ("enable", 2),
          ("drop", 3),
          ("dropAndLog", 4))
    )


_CaqAclArpInspAddrValidation_Type.__name__ = "Integer32"
_CaqAclArpInspAddrValidation_Object = MibScalar
caqAclArpInspAddrValidation = _CaqAclArpInspAddrValidation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 8, 3),
    _CaqAclArpInspAddrValidation_Type()
)
caqAclArpInspAddrValidation.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqAclArpInspAddrValidation.setStatus("current")
if mibBuilder.loadTexts:
    caqAclArpInspAddrValidation.setDescription("Indicates whether for ARP packets checking for valid source MAC and source IP address specified in ARP header is enabled. It also indicates the action taken when the addresses are not valid. If this object value is disable(1), the device will not check for valid MAC and IP address for ARP packets. If this object value is enable(2), the device will check for valid MAC and IP address for ARP packets. A syslog message is generated if the addresses check fails. If this object value is drop(3), the device will check for valid MAC and IP addresses. ARP packets whose have illegal MAC and IP addresses will be dropped. If this object value is dropAndLog(4), the device will check for valid MAC and IP addresses. ARP packets whose have invalid MAC and IP addresses will be dropped and logged into caqIpFlowLoggingTable.")
_CaqArpInspGlobalForwardedPkts_Type = Counter64
_CaqArpInspGlobalForwardedPkts_Object = MibScalar
caqArpInspGlobalForwardedPkts = _CaqArpInspGlobalForwardedPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 8, 4),
    _CaqArpInspGlobalForwardedPkts_Type()
)
caqArpInspGlobalForwardedPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqArpInspGlobalForwardedPkts.setStatus("current")
if mibBuilder.loadTexts:
    caqArpInspGlobalForwardedPkts.setUnits("packets")
if mibBuilder.loadTexts:
    caqArpInspGlobalForwardedPkts.setDescription("Indicates the total number of packets subjected to ARP Inspection is forwarded.")
_CaqArpInspGlobalDroppedPkts_Type = Counter64
_CaqArpInspGlobalDroppedPkts_Object = MibScalar
caqArpInspGlobalDroppedPkts = _CaqArpInspGlobalDroppedPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 8, 5),
    _CaqArpInspGlobalDroppedPkts_Type()
)
caqArpInspGlobalDroppedPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqArpInspGlobalDroppedPkts.setStatus("current")
if mibBuilder.loadTexts:
    caqArpInspGlobalDroppedPkts.setUnits("packets")
if mibBuilder.loadTexts:
    caqArpInspGlobalDroppedPkts.setDescription("Indicates the total number of packets subjected to ARP Inspection is dropped.")
_CaqRARPForwardedPkts_Type = Counter64
_CaqRARPForwardedPkts_Object = MibScalar
caqRARPForwardedPkts = _CaqRARPForwardedPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 8, 6),
    _CaqRARPForwardedPkts_Type()
)
caqRARPForwardedPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqRARPForwardedPkts.setStatus("current")
if mibBuilder.loadTexts:
    caqRARPForwardedPkts.setUnits("packets")
if mibBuilder.loadTexts:
    caqRARPForwardedPkts.setDescription("Indicates the total number of packets subjected to Reverse ARP (RARP) Inspection is forwarded.")
_CaqMatchedMacFailedPkts_Type = Counter64
_CaqMatchedMacFailedPkts_Object = MibScalar
caqMatchedMacFailedPkts = _CaqMatchedMacFailedPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 8, 7),
    _CaqMatchedMacFailedPkts_Type()
)
caqMatchedMacFailedPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqMatchedMacFailedPkts.setStatus("current")
if mibBuilder.loadTexts:
    caqMatchedMacFailedPkts.setUnits("packets")
if mibBuilder.loadTexts:
    caqMatchedMacFailedPkts.setDescription("Indicates the total number of packets subjected to ARP Inspection whose MAC address specified in the ethernet header and the source MAC address specified in ARP header does not match.")
_CaqAddrValidationFailedPkts_Type = Counter64
_CaqAddrValidationFailedPkts_Object = MibScalar
caqAddrValidationFailedPkts = _CaqAddrValidationFailedPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 8, 8),
    _CaqAddrValidationFailedPkts_Type()
)
caqAddrValidationFailedPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqAddrValidationFailedPkts.setStatus("current")
if mibBuilder.loadTexts:
    caqAddrValidationFailedPkts.setUnits("packets")
if mibBuilder.loadTexts:
    caqAddrValidationFailedPkts.setDescription("Indicates the total number of ARP packets that have invalid source MAC address or invalid source IP address specified in the ARP header.")
_CaqArpInspIpDroppedPkts_Type = Counter64
_CaqArpInspIpDroppedPkts_Object = MibScalar
caqArpInspIpDroppedPkts = _CaqArpInspIpDroppedPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 8, 9),
    _CaqArpInspIpDroppedPkts_Type()
)
caqArpInspIpDroppedPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqArpInspIpDroppedPkts.setStatus("current")
if mibBuilder.loadTexts:
    caqArpInspIpDroppedPkts.setUnits("packets")
if mibBuilder.loadTexts:
    caqArpInspIpDroppedPkts.setDescription("Indicates the total number of IP packets dropped by ARP Inspection because of invalid IP address.")
_CaqArpInspStatsTable_Object = MibTable
caqArpInspStatsTable = _CaqArpInspStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 8, 10)
)
if mibBuilder.loadTexts:
    caqArpInspStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    caqArpInspStatsTable.setDescription("A table containing ARP Inspection statistics counter per ACL.")
_CaqArpInspStatsEntry_Object = MibTableRow
caqArpInspStatsEntry = _CaqArpInspStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 8, 10, 1)
)
caqArpInspStatsEntry.setIndexNames(
    (1, "CISCO-CATOS-ACL-QOS-MIB", "caqArpInspAclName"),
)
if mibBuilder.loadTexts:
    caqArpInspStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqArpInspStatsEntry.setDescription("An entry contains the numbers of packet permitted or denied per ACL.")
_CaqArpInspAclName_Type = CaqAclName
_CaqArpInspAclName_Object = MibTableColumn
caqArpInspAclName = _CaqArpInspAclName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 8, 10, 1, 1),
    _CaqArpInspAclName_Type()
)
caqArpInspAclName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqArpInspAclName.setStatus("current")
if mibBuilder.loadTexts:
    caqArpInspAclName.setDescription("The name of an ACL that contains ACE used for ARP Inspection.")
_CaqArpInspForwardedPackets_Type = Counter64
_CaqArpInspForwardedPackets_Object = MibTableColumn
caqArpInspForwardedPackets = _CaqArpInspForwardedPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 8, 10, 1, 2),
    _CaqArpInspForwardedPackets_Type()
)
caqArpInspForwardedPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqArpInspForwardedPackets.setStatus("current")
if mibBuilder.loadTexts:
    caqArpInspForwardedPackets.setUnits("packets")
if mibBuilder.loadTexts:
    caqArpInspForwardedPackets.setDescription("Indicates the number of packets subjected to ARP Inspection is forwarded by this ACL.")
_CaqArpInspDroppedPackets_Type = Counter64
_CaqArpInspDroppedPackets_Object = MibTableColumn
caqArpInspDroppedPackets = _CaqArpInspDroppedPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 8, 10, 1, 3),
    _CaqArpInspDroppedPackets_Type()
)
caqArpInspDroppedPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqArpInspDroppedPackets.setStatus("current")
if mibBuilder.loadTexts:
    caqArpInspDroppedPackets.setUnits("packets")
if mibBuilder.loadTexts:
    caqArpInspDroppedPackets.setDescription("Indicates the number of packets subjected to ARP Inspection is dropped by this ACL.")
_CaqIfArpInspConfigTable_Object = MibTable
caqIfArpInspConfigTable = _CaqIfArpInspConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 8, 11)
)
if mibBuilder.loadTexts:
    caqIfArpInspConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    caqIfArpInspConfigTable.setDescription("This table contains the configuration of several threshold values related to ARP Inspection at each physical interface.")
_CaqIfArpInspConfigEntry_Object = MibTableRow
caqIfArpInspConfigEntry = _CaqIfArpInspConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 8, 11, 1)
)
caqIfArpInspConfigEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    caqIfArpInspConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqIfArpInspConfigEntry.setDescription("Each entry contains the configuration for drop threshold and shutdown threshold for ARP Inspection at each physical interface that supports this feature. Some of the interfaces (but not limited to) for which this feature might be applicable are: ifType = ethernetCsmacd(6).")


class _CaqIfArpInspDropThreshold_Type(Unsigned32):
    """Custom type caqIfArpInspDropThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 5000),
    )


_CaqIfArpInspDropThreshold_Type.__name__ = "Unsigned32"
_CaqIfArpInspDropThreshold_Object = MibTableColumn
caqIfArpInspDropThreshold = _CaqIfArpInspDropThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 8, 11, 1, 1),
    _CaqIfArpInspDropThreshold_Type()
)
caqIfArpInspDropThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqIfArpInspDropThreshold.setStatus("current")
if mibBuilder.loadTexts:
    caqIfArpInspDropThreshold.setUnits("packet per second")
if mibBuilder.loadTexts:
    caqIfArpInspDropThreshold.setDescription("Indicates the drop threshold value where excess packets of a traffic flow subjected to ARP Inspection will be dropped if its rate is greater than this threshold value. If the value of this object is 0, no rate limit is applied for dropping ARP traffic at this interface.")


class _CaqIfArpInspShutdownThreshold_Type(Unsigned32):
    """Custom type caqIfArpInspShutdownThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 5000),
    )


_CaqIfArpInspShutdownThreshold_Type.__name__ = "Unsigned32"
_CaqIfArpInspShutdownThreshold_Object = MibTableColumn
caqIfArpInspShutdownThreshold = _CaqIfArpInspShutdownThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 8, 11, 1, 2),
    _CaqIfArpInspShutdownThreshold_Type()
)
caqIfArpInspShutdownThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqIfArpInspShutdownThreshold.setStatus("current")
if mibBuilder.loadTexts:
    caqIfArpInspShutdownThreshold.setUnits("packet per second")
if mibBuilder.loadTexts:
    caqIfArpInspShutdownThreshold.setDescription("Indicates the threshold value where the interface will be shutdown if traffic rate subjected to ARP Inspection is greater than this threshold value. If the value of this object is 0, no ARP traffic rate limit is applied for shutting down the interface.")
_CaqAclHitCountObjects_ObjectIdentity = ObjectIdentity
caqAclHitCountObjects = _CaqAclHitCountObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 9)
)


class _CaqAclHitCountVlansLow_Type(OctetString):
    """Custom type caqAclHitCountVlansLow based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 256),
    )


_CaqAclHitCountVlansLow_Type.__name__ = "OctetString"
_CaqAclHitCountVlansLow_Object = MibScalar
caqAclHitCountVlansLow = _CaqAclHitCountVlansLow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 9, 1),
    _CaqAclHitCountVlansLow_Type()
)
caqAclHitCountVlansLow.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqAclHitCountVlansLow.setStatus("current")
if mibBuilder.loadTexts:
    caqAclHitCountVlansLow.setDescription("A string of octets containing one bit per VLAN for VLANs with VlanIndex value of 0 to 2047. The first octet corresponds to VLANs with VlanIndex values of 0 through 7; the second octet to VLANs 8 through 15; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. For each VLAN, if ACL hit count feature is enabled then the bit corresponding to that VLAN is set to '1'. Note that if the length of this string is less than 256 octets, any 'missing' octets are assumed to contain the value zero. A NMS may omit any zero-valued octets from the end of this string in order to reduce SetPDU size, and the agent may also omit zero-valued trailing octets, to reduce the size of GetResponse PDUs. This object is only instantiated when the vlanAclHitCount(0) bit is set to '1' in the caqAclFeatureCpb object.")


class _CaqAclHitCountVlansHigh_Type(OctetString):
    """Custom type caqAclHitCountVlansHigh based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 256),
    )


_CaqAclHitCountVlansHigh_Type.__name__ = "OctetString"
_CaqAclHitCountVlansHigh_Object = MibScalar
caqAclHitCountVlansHigh = _CaqAclHitCountVlansHigh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 9, 2),
    _CaqAclHitCountVlansHigh_Type()
)
caqAclHitCountVlansHigh.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqAclHitCountVlansHigh.setStatus("current")
if mibBuilder.loadTexts:
    caqAclHitCountVlansHigh.setDescription("A string of octets containing one bit per VLAN for VLANs with VlanIndex value of 2048 to 4095. The first octet corresponds to VLANs with VlanIndex values of 2048 through 2055; the second octet to VLANs 2056 through 2063; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. For each VLAN, if ACL hit count feature is enabled then the bit corresponding to that VLAN is set to '1'. Note that if the length of this string is less than 256 octets, any 'missing' octets are assumed to contain the value zero. A NMS may omit any zero-valued octets from the end of this string in order to reduce SetPDU size, and the agent may also omit zero-valued trailing octets, to reduce the size of GetResponse PDUs. This object is only instantiated when the vlanAclHitCount(0) bit is set to '1' in the caqAclFeatureCpb object.")
_CaqAclHitCountPortList_Type = CiscoPortList
_CaqAclHitCountPortList_Object = MibScalar
caqAclHitCountPortList = _CaqAclHitCountPortList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 9, 3),
    _CaqAclHitCountPortList_Type()
)
caqAclHitCountPortList.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqAclHitCountPortList.setStatus("current")
if mibBuilder.loadTexts:
    caqAclHitCountPortList.setDescription("Indicates the set of physical port(s), in bridge port number, where ACL hit count feature is enabled. For each port, if ACL hit count feature is enabled then the bit corresponding to that port is set to '1'. This object is only instantiated when the portAclHitCount(1) bit is set to '1' in the caqAclFeatureCpb object.")
_CaqAclHitCountTable_Object = MibTable
caqAclHitCountTable = _CaqAclHitCountTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 9, 4)
)
if mibBuilder.loadTexts:
    caqAclHitCountTable.setStatus("current")
if mibBuilder.loadTexts:
    caqAclHitCountTable.setDescription("This table provides the hit count configuration on ACLs which support this feature.")
_CaqAclHitCountEntry_Object = MibTableRow
caqAclHitCountEntry = _CaqAclHitCountEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 9, 4, 1)
)
caqAclHitCountEntry.setIndexNames(
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqAclHitCountAclType"),
    (1, "CISCO-CATOS-ACL-QOS-MIB", "caqAclHitCountAclName"),
)
if mibBuilder.loadTexts:
    caqAclHitCountEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqAclHitCountEntry.setDescription("An entry indicates whether the hit count feature is enabled on a particular ACL as well as its statistic collection mode.")
_CaqAclHitCountAclType_Type = CaqHitCountAclType
_CaqAclHitCountAclType_Object = MibTableColumn
caqAclHitCountAclType = _CaqAclHitCountAclType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 9, 4, 1, 1),
    _CaqAclHitCountAclType_Type()
)
caqAclHitCountAclType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqAclHitCountAclType.setStatus("current")
if mibBuilder.loadTexts:
    caqAclHitCountAclType.setDescription("Indicates the type of ACL. ipSecurity(1) indicates that this ACL is an IP Security ACL. ipxSecurity(2) indicates that this ACL is an IPX Security ACL. macSecurity(3) indicates that this ACL is a MAC Security ACL.")
_CaqAclHitCountAclName_Type = CaqAclName
_CaqAclHitCountAclName_Object = MibTableColumn
caqAclHitCountAclName = _CaqAclHitCountAclName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 9, 4, 1, 2),
    _CaqAclHitCountAclName_Type()
)
caqAclHitCountAclName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqAclHitCountAclName.setStatus("current")
if mibBuilder.loadTexts:
    caqAclHitCountAclName.setDescription("Indicates the ACL name which should exist in the ACL tables e.g. in caqIpAceTable. This ACL must be matching the type specified in caqAclHitCountAclType in the same row.")
_CaqAclHitCountEnable_Type = TruthValue
_CaqAclHitCountEnable_Object = MibTableColumn
caqAclHitCountEnable = _CaqAclHitCountEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 9, 4, 1, 3),
    _CaqAclHitCountEnable_Type()
)
caqAclHitCountEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqAclHitCountEnable.setStatus("current")
if mibBuilder.loadTexts:
    caqAclHitCountEnable.setDescription("Indicates whether this ACL hit count is enabled.")
_CaqAceHitCountTable_Object = MibTable
caqAceHitCountTable = _CaqAceHitCountTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 9, 5)
)
if mibBuilder.loadTexts:
    caqAceHitCountTable.setStatus("current")
if mibBuilder.loadTexts:
    caqAceHitCountTable.setDescription("This table provides the hit count configuration on ACEs which support this feature.")
_CaqAceHitCountEntry_Object = MibTableRow
caqAceHitCountEntry = _CaqAceHitCountEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 9, 5, 1)
)
caqAceHitCountEntry.setIndexNames(
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqAceHitCountAclType"),
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqAceHitCountAclName"),
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqAceHitCountAceIndex"),
)
if mibBuilder.loadTexts:
    caqAceHitCountEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqAceHitCountEntry.setDescription("An entry indicates whether the hit count feature is enabled on a particular ACE as well as its hit count statistic.")
_CaqAceHitCountAclType_Type = CaqHitCountAclType
_CaqAceHitCountAclType_Object = MibTableColumn
caqAceHitCountAclType = _CaqAceHitCountAclType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 9, 5, 1, 1),
    _CaqAceHitCountAclType_Type()
)
caqAceHitCountAclType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqAceHitCountAclType.setStatus("current")
if mibBuilder.loadTexts:
    caqAceHitCountAclType.setDescription("Indicates the type of ACL. ipSecurity(1) indicates that this ACL is an IP Security ACL. ipxSecurity(2) indicates that this ACL is an IPX Security ACL. macSecurity(3) indicates that this ACL is a MAC Security ACL.")
_CaqAceHitCountAclName_Type = CaqAclName
_CaqAceHitCountAclName_Object = MibTableColumn
caqAceHitCountAclName = _CaqAceHitCountAclName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 9, 5, 1, 2),
    _CaqAceHitCountAclName_Type()
)
caqAceHitCountAclName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqAceHitCountAclName.setStatus("current")
if mibBuilder.loadTexts:
    caqAceHitCountAclName.setDescription("Indicates the ACL name which should exist in the ACL tables e.g. in caqIpAceTable. This ACL must be matching the type specified in caqAceHitCountAclType in the same row.")


class _CaqAceHitCountAceIndex_Type(Unsigned32):
    """Custom type caqAceHitCountAceIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CaqAceHitCountAceIndex_Type.__name__ = "Unsigned32"
_CaqAceHitCountAceIndex_Object = MibTableColumn
caqAceHitCountAceIndex = _CaqAceHitCountAceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 9, 5, 1, 3),
    _CaqAceHitCountAceIndex_Type()
)
caqAceHitCountAceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqAceHitCountAceIndex.setStatus("current")
if mibBuilder.loadTexts:
    caqAceHitCountAceIndex.setDescription("The index of an ACE within an ACL.")
_CaqAceHitCountEnable_Type = TruthValue
_CaqAceHitCountEnable_Object = MibTableColumn
caqAceHitCountEnable = _CaqAceHitCountEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 9, 5, 1, 4),
    _CaqAceHitCountEnable_Type()
)
caqAceHitCountEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caqAceHitCountEnable.setStatus("current")
if mibBuilder.loadTexts:
    caqAceHitCountEnable.setDescription("Indicates whether this ACE hit count is enabled.")
_CaqAceIngressHitCount_Type = Counter64
_CaqAceIngressHitCount_Object = MibTableColumn
caqAceIngressHitCount = _CaqAceIngressHitCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 9, 5, 1, 5),
    _CaqAceIngressHitCount_Type()
)
caqAceIngressHitCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqAceIngressHitCount.setStatus("current")
if mibBuilder.loadTexts:
    caqAceIngressHitCount.setDescription("Indicates number of hit count for this ACE for ingress traffic.")
_CaqAceEgressHitCount_Type = Counter64
_CaqAceEgressHitCount_Object = MibTableColumn
caqAceEgressHitCount = _CaqAceEgressHitCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 9, 5, 1, 6),
    _CaqAceEgressHitCount_Type()
)
caqAceEgressHitCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqAceEgressHitCount.setStatus("current")
if mibBuilder.loadTexts:
    caqAceEgressHitCount.setDescription("Indicates number of hit count for this ACE for egress traffic.")
_CaqIfAclHitCountTable_Object = MibTable
caqIfAclHitCountTable = _CaqIfAclHitCountTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 9, 6)
)
if mibBuilder.loadTexts:
    caqIfAclHitCountTable.setStatus("current")
if mibBuilder.loadTexts:
    caqIfAclHitCountTable.setDescription("This table provides the ACL hit count statistics at an interface. An interface can be a physical port if the bit portAclHitCount(1) is set in the object caqAclFeatureCpb or a VLAN if the bit vlanAclHitCount(0) is set in the object caqAclFeatureCpb.")
_CaqIfAclHitCountEntry_Object = MibTableRow
caqIfAclHitCountEntry = _CaqIfAclHitCountEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 9, 6, 1)
)
caqIfAclHitCountEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqIfAclHitCountAclType"),
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqIfAclHitCountAclName"),
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqIfAclHitCountAceIndex"),
)
if mibBuilder.loadTexts:
    caqIfAclHitCountEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqIfAclHitCountEntry.setDescription("Each entry indicates the number of hit count at each ACE belonged to an ACL which supports hit count collection at an interface where the ACL is attached.")
_CaqIfAclHitCountAclType_Type = CaqHitCountAclType
_CaqIfAclHitCountAclType_Object = MibTableColumn
caqIfAclHitCountAclType = _CaqIfAclHitCountAclType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 9, 6, 1, 1),
    _CaqIfAclHitCountAclType_Type()
)
caqIfAclHitCountAclType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqIfAclHitCountAclType.setStatus("current")
if mibBuilder.loadTexts:
    caqIfAclHitCountAclType.setDescription("Indicates the type of ACL. ipSecurity(1) indicates that this ACL is an IP Security ACL. ipxSecurity(2) indicates that this ACL is an IPX Security ACL. macSecurity(3) indicates that this ACL is a MAC Security ACL.")
_CaqIfAclHitCountAclName_Type = CaqAclName
_CaqIfAclHitCountAclName_Object = MibTableColumn
caqIfAclHitCountAclName = _CaqIfAclHitCountAclName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 9, 6, 1, 2),
    _CaqIfAclHitCountAclName_Type()
)
caqIfAclHitCountAclName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqIfAclHitCountAclName.setStatus("current")
if mibBuilder.loadTexts:
    caqIfAclHitCountAclName.setDescription("Indicates the ACL name which should exist in the ACL tables e.g. in caqIpAceTable. This ACL must be matching the type specified in caqIfAclHitCountAclType in the same row.")


class _CaqIfAclHitCountAceIndex_Type(Unsigned32):
    """Custom type caqIfAclHitCountAceIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CaqIfAclHitCountAceIndex_Type.__name__ = "Unsigned32"
_CaqIfAclHitCountAceIndex_Object = MibTableColumn
caqIfAclHitCountAceIndex = _CaqIfAclHitCountAceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 9, 6, 1, 3),
    _CaqIfAclHitCountAceIndex_Type()
)
caqIfAclHitCountAceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqIfAclHitCountAceIndex.setStatus("current")
if mibBuilder.loadTexts:
    caqIfAclHitCountAceIndex.setDescription("The index of an ACE within an ACL.")
_CaqIfAclIngressHitCount_Type = Counter64
_CaqIfAclIngressHitCount_Object = MibTableColumn
caqIfAclIngressHitCount = _CaqIfAclIngressHitCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 9, 6, 1, 4),
    _CaqIfAclIngressHitCount_Type()
)
caqIfAclIngressHitCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIfAclIngressHitCount.setStatus("current")
if mibBuilder.loadTexts:
    caqIfAclIngressHitCount.setDescription("Indicates the number of hit count of this ACE for ingress traffic on this interface.")
_CaqIfAclEgressHitCount_Type = Counter64
_CaqIfAclEgressHitCount_Object = MibTableColumn
caqIfAclEgressHitCount = _CaqIfAclEgressHitCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 9, 6, 1, 5),
    _CaqIfAclEgressHitCount_Type()
)
caqIfAclEgressHitCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIfAclEgressHitCount.setStatus("current")
if mibBuilder.loadTexts:
    caqIfAclEgressHitCount.setDescription("Indicates the number of hit count of this ACE for egress traffic on this interface.")
_CaqDownloadAclObjects_ObjectIdentity = ObjectIdentity
caqDownloadAclObjects = _CaqDownloadAclObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10)
)
_CaqDownloadAclInfoTable_Object = MibTable
caqDownloadAclInfoTable = _CaqDownloadAclInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 1)
)
if mibBuilder.loadTexts:
    caqDownloadAclInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    caqDownloadAclInfoTable.setDescription("This table provides the management information for downloaded ACLs.")
_CaqDownloadAclInfoEntry_Object = MibTableRow
caqDownloadAclInfoEntry = _CaqDownloadAclInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 1, 1)
)
caqDownloadAclInfoEntry.setIndexNames(
    (1, "CISCO-CATOS-ACL-QOS-MIB", "caqDownloadAclName"),
)
if mibBuilder.loadTexts:
    caqDownloadAclInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqDownloadAclInfoEntry.setDescription("An entry is populated for each downloaded ACL in the device.")


class _CaqDownloadAclName_Type(SnmpAdminString):
    """Custom type caqDownloadAclName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CaqDownloadAclName_Type.__name__ = "SnmpAdminString"
_CaqDownloadAclName_Object = MibTableColumn
caqDownloadAclName = _CaqDownloadAclName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 1, 1, 1),
    _CaqDownloadAclName_Type()
)
caqDownloadAclName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqDownloadAclName.setStatus("current")
if mibBuilder.loadTexts:
    caqDownloadAclName.setDescription("This object indicates the name of a downloaded ACL.")
_CaqDownloadAclUserCount_Type = Unsigned32
_CaqDownloadAclUserCount_Object = MibTableColumn
caqDownloadAclUserCount = _CaqDownloadAclUserCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 1, 1, 2),
    _CaqDownloadAclUserCount_Type()
)
caqDownloadAclUserCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqDownloadAclUserCount.setStatus("current")
if mibBuilder.loadTexts:
    caqDownloadAclUserCount.setDescription("This object indicates the number of users (i.e., authenticated hosts) who are using this downloaded ACL.")
_CaqDownloadAclDownloadTime_Type = DateAndTime
_CaqDownloadAclDownloadTime_Object = MibTableColumn
caqDownloadAclDownloadTime = _CaqDownloadAclDownloadTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 1, 1, 3),
    _CaqDownloadAclDownloadTime_Type()
)
caqDownloadAclDownloadTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqDownloadAclDownloadTime.setStatus("current")
if mibBuilder.loadTexts:
    caqDownloadAclDownloadTime.setDescription("This object indicates the time when this ACL is downloaded to the device.")
_CaqIpDownloadAceTable_Object = MibTable
caqIpDownloadAceTable = _CaqIpDownloadAceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 2)
)
if mibBuilder.loadTexts:
    caqIpDownloadAceTable.setStatus("current")
if mibBuilder.loadTexts:
    caqIpDownloadAceTable.setDescription("This table contains a list of downloaded IP ACEs for security purpose. Each ACE consists of a filter specification and behavior associated with it which describes what action to carry out on packets which match. An ACL is defined as the set of ACEs. Each ACE is named by a combination of an AclName and an ACE index, such that all the ACEs which are named using the same AclName are part of the same ACL.")
_CaqIpDownloadAceEntry_Object = MibTableRow
caqIpDownloadAceEntry = _CaqIpDownloadAceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 2, 1)
)
caqIpDownloadAceEntry.setIndexNames(
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqIpDownloadAclName"),
    (0, "CISCO-CATOS-ACL-QOS-MIB", "caqIpDownloadAceIndex"),
)
if mibBuilder.loadTexts:
    caqIpDownloadAceEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqIpDownloadAceEntry.setDescription("An entry defines an ACE, consisting of a set of match criteria. For a packet to match an entry, it has to match all the criteria specified in that entry.")
_CaqIpDownloadAclName_Type = SnmpAdminString
_CaqIpDownloadAclName_Object = MibTableColumn
caqIpDownloadAclName = _CaqIpDownloadAclName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 2, 1, 1),
    _CaqIpDownloadAclName_Type()
)
caqIpDownloadAclName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqIpDownloadAclName.setStatus("current")
if mibBuilder.loadTexts:
    caqIpDownloadAclName.setDescription("The name of a downloaded IP ACL.")
_CaqIpDownloadAceIndex_Type = Unsigned32
_CaqIpDownloadAceIndex_Object = MibTableColumn
caqIpDownloadAceIndex = _CaqIpDownloadAceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 2, 1, 2),
    _CaqIpDownloadAceIndex_Type()
)
caqIpDownloadAceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caqIpDownloadAceIndex.setStatus("current")
if mibBuilder.loadTexts:
    caqIpDownloadAceIndex.setDescription("The index of an ACE within a downloaded ACL.")


class _CaqIpDownloadAceMatchedAction_Type(Integer32):
    """Custom type caqIpDownloadAceMatchedAction based on Integer32"""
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
        *(("permit", 1),
          ("deny", 2),
          ("denyAndLog", 3),
          ("permitAndCapture", 4))
    )


_CaqIpDownloadAceMatchedAction_Type.__name__ = "Integer32"
_CaqIpDownloadAceMatchedAction_Object = MibTableColumn
caqIpDownloadAceMatchedAction = _CaqIpDownloadAceMatchedAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 2, 1, 3),
    _CaqIpDownloadAceMatchedAction_Type()
)
caqIpDownloadAceMatchedAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpDownloadAceMatchedAction.setStatus("current")
if mibBuilder.loadTexts:
    caqIpDownloadAceMatchedAction.setDescription("Indicates the action to be taken if a packet matches this ACE. If 'permit' is specified, the matched packet will be allowed through the device. If 'deny' is specified, the matched packet will be blocked and dropped. If 'denyAndLog' is specified, the matched packet will be blocked, dropped and logged. If 'permitAndCapture' is specified, the matched packet will be allowed, and a copy of it will be forwarded to capture port(s).")
_CaqIpDownloadAceProtocolType_Type = CiscoIpProtocol
_CaqIpDownloadAceProtocolType_Object = MibTableColumn
caqIpDownloadAceProtocolType = _CaqIpDownloadAceProtocolType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 2, 1, 4),
    _CaqIpDownloadAceProtocolType_Type()
)
caqIpDownloadAceProtocolType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpDownloadAceProtocolType.setStatus("current")
if mibBuilder.loadTexts:
    caqIpDownloadAceProtocolType.setReference("RFC 1700, Assigned Numbers.")
if mibBuilder.loadTexts:
    caqIpDownloadAceProtocolType.setDescription("The protocol number field in the IP header used to indicate the higher layer protocol as specified in RFC 1700. A value value of 0 matches every IP packet. For example : 0 is IP, 1 is ICMP, 2 is IGMP, 4 is IP in IP encapsulation, 6 is TCP, 9 is IGRP, 17 is UDP, 47 is GRE, 50 is ESP, 51 is AH, 88 is IGRP, 89 is OSPF, 94 is KA9Q/NOS compatible IP over IP, 103 is PIMv2, 108 is PCP.")
_CaqIpDownloadAceAddrType_Type = InetAddressType
_CaqIpDownloadAceAddrType_Object = MibTableColumn
caqIpDownloadAceAddrType = _CaqIpDownloadAceAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 2, 1, 5),
    _CaqIpDownloadAceAddrType_Type()
)
caqIpDownloadAceAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpDownloadAceAddrType.setStatus("current")
if mibBuilder.loadTexts:
    caqIpDownloadAceAddrType.setDescription("The type of IP address used by this ACE entry.")
_CaqIpDownloadAceSrcIp_Type = InetAddress
_CaqIpDownloadAceSrcIp_Object = MibTableColumn
caqIpDownloadAceSrcIp = _CaqIpDownloadAceSrcIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 2, 1, 6),
    _CaqIpDownloadAceSrcIp_Type()
)
caqIpDownloadAceSrcIp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpDownloadAceSrcIp.setStatus("current")
if mibBuilder.loadTexts:
    caqIpDownloadAceSrcIp.setDescription("The specified source IP address. The packet's source address is AND-ed with the value of caqIpDownloadAceSrcIpMask and then compared against the value of this object. If this object value is 0.0.0.0, and the value of caqIpDownloadAceSrcIpMask object in the same entry is 255.255.255.255, this entry matches any source IP address.")
_CaqIpDownloadAceSrcIpMask_Type = InetAddress
_CaqIpDownloadAceSrcIpMask_Object = MibTableColumn
caqIpDownloadAceSrcIpMask = _CaqIpDownloadAceSrcIpMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 2, 1, 7),
    _CaqIpDownloadAceSrcIpMask_Type()
)
caqIpDownloadAceSrcIpMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpDownloadAceSrcIpMask.setStatus("current")
if mibBuilder.loadTexts:
    caqIpDownloadAceSrcIpMask.setDescription("The specified source IP address mask.")


class _CaqIpDownloadAceSrcPortOp_Type(Integer32):
    """Custom type caqIpDownloadAceSrcPortOp based on Integer32"""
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
        *(("noOperator", 1),
          ("lt", 2),
          ("gt", 3),
          ("eq", 4),
          ("neq", 5),
          ("range", 6))
    )


_CaqIpDownloadAceSrcPortOp_Type.__name__ = "Integer32"
_CaqIpDownloadAceSrcPortOp_Object = MibTableColumn
caqIpDownloadAceSrcPortOp = _CaqIpDownloadAceSrcPortOp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 2, 1, 8),
    _CaqIpDownloadAceSrcPortOp_Type()
)
caqIpDownloadAceSrcPortOp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpDownloadAceSrcPortOp.setStatus("current")
if mibBuilder.loadTexts:
    caqIpDownloadAceSrcPortOp.setDescription("Indicates how a packet's source TCP/UDP port number is to be compared. 'noOperator', which is the default value, means that no comparison is to be made with the source TCP/UDP port number. 'lt' means less than, 'gt' means greater than, 'eq' means equal, 'neq' means not equal. Those 4 operators are using the caqIpDownloadAceSrcPort object as an operand which is the only one needed. 'range' means that it compares the port value between two numbers, so this operator needs 2 operands. One operand is the starting port number of the range which is caqIpDownloadAceSrcPort object, and the other operand is the ending port number of the range which the caqIpDownloadAceSrcPortRange object is in.")
_CaqIpDownloadAceSrcPort_Type = InetPortNumber
_CaqIpDownloadAceSrcPort_Object = MibTableColumn
caqIpDownloadAceSrcPort = _CaqIpDownloadAceSrcPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 2, 1, 9),
    _CaqIpDownloadAceSrcPort_Type()
)
caqIpDownloadAceSrcPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpDownloadAceSrcPort.setStatus("current")
if mibBuilder.loadTexts:
    caqIpDownloadAceSrcPort.setDescription("The source port number of the TCP or UDP protocol. If the caqIpDownloadAceSrcPortOp object in the same row is 'range', this object will be the starting port number of the port range.")
_CaqIpDownloadAceSrcPortRange_Type = InetPortNumber
_CaqIpDownloadAceSrcPortRange_Object = MibTableColumn
caqIpDownloadAceSrcPortRange = _CaqIpDownloadAceSrcPortRange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 2, 1, 10),
    _CaqIpDownloadAceSrcPortRange_Type()
)
caqIpDownloadAceSrcPortRange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpDownloadAceSrcPortRange.setStatus("current")
if mibBuilder.loadTexts:
    caqIpDownloadAceSrcPortRange.setDescription("The source port number of the TCP or UDP protocol. If the caqIpDownloadAceSrcPortOp object in the same row is 'range', this object will be the ending port number of the port range, otherwise the value of this object is ignored.")
_CaqIpDownloadAceDestIp_Type = InetAddress
_CaqIpDownloadAceDestIp_Object = MibTableColumn
caqIpDownloadAceDestIp = _CaqIpDownloadAceDestIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 2, 1, 11),
    _CaqIpDownloadAceDestIp_Type()
)
caqIpDownloadAceDestIp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpDownloadAceDestIp.setStatus("current")
if mibBuilder.loadTexts:
    caqIpDownloadAceDestIp.setDescription("The specified destination IP address. The packet's destination address is AND-ed with the value of caqIpDownloadAceDestIpMask and then compared against the value of this object. If this object value is 0.0.0.0 and the value of caqIpDownloadAceDestIpMask object in the same entry is 255.255.255.255, this entry matches any destination IP address.")
_CaqIpDownloadAceDestIpMask_Type = InetAddress
_CaqIpDownloadAceDestIpMask_Object = MibTableColumn
caqIpDownloadAceDestIpMask = _CaqIpDownloadAceDestIpMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 2, 1, 12),
    _CaqIpDownloadAceDestIpMask_Type()
)
caqIpDownloadAceDestIpMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpDownloadAceDestIpMask.setStatus("current")
if mibBuilder.loadTexts:
    caqIpDownloadAceDestIpMask.setDescription("The specified destination IP address mask.")


class _CaqIpDownloadAceDestPortOp_Type(Integer32):
    """Custom type caqIpDownloadAceDestPortOp based on Integer32"""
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
        *(("noOperator", 1),
          ("lt", 2),
          ("gt", 3),
          ("eq", 4),
          ("neq", 5),
          ("range", 6))
    )


_CaqIpDownloadAceDestPortOp_Type.__name__ = "Integer32"
_CaqIpDownloadAceDestPortOp_Object = MibTableColumn
caqIpDownloadAceDestPortOp = _CaqIpDownloadAceDestPortOp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 2, 1, 13),
    _CaqIpDownloadAceDestPortOp_Type()
)
caqIpDownloadAceDestPortOp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpDownloadAceDestPortOp.setStatus("current")
if mibBuilder.loadTexts:
    caqIpDownloadAceDestPortOp.setDescription("Indicates how a packet's destination TCP/UDP port number is to be compared. 'noOperator', which is the default value, means that no comparison is to be made with the destination TCP/UDP port number. 'lt' means less than. 'gt' means greater than. 'eq' means equal. 'neq' means not equal. Those 4 operators are using the caqIpDownloadAceDestPort object as an operand which is the only one needed. 'range' means that it compares the port value between two numbers, so this operator needs 2 operands. One operand is the starting port number of the range which is caqIpDownloadAceDestPort object, and the other operand is the ending port number of the range which the caqIpDownloadAceDestPortRange object is in.")
_CaqIpDownloadAceDestPort_Type = InetPortNumber
_CaqIpDownloadAceDestPort_Object = MibTableColumn
caqIpDownloadAceDestPort = _CaqIpDownloadAceDestPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 2, 1, 14),
    _CaqIpDownloadAceDestPort_Type()
)
caqIpDownloadAceDestPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpDownloadAceDestPort.setStatus("current")
if mibBuilder.loadTexts:
    caqIpDownloadAceDestPort.setDescription("The destination port number of the TCP or UDP protocol. If the caqIpDownloadAceDestPortOp object in the same row is 'range' this object will be the starting port number of the port range.")
_CaqIpDownloadAceDestPortRange_Type = InetPortNumber
_CaqIpDownloadAceDestPortRange_Object = MibTableColumn
caqIpDownloadAceDestPortRange = _CaqIpDownloadAceDestPortRange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 2, 1, 15),
    _CaqIpDownloadAceDestPortRange_Type()
)
caqIpDownloadAceDestPortRange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpDownloadAceDestPortRange.setStatus("current")
if mibBuilder.loadTexts:
    caqIpDownloadAceDestPortRange.setDescription("The destination port number of the TCP or UDP protocol. If the caqIpDownloadAceDestPortOp object in the same row is 'range', this object will be the ending port number of the port range, otherwise this object value is ignored.")


class _CaqIpDownloadAceTosMatchCriteria_Type(Integer32):
    """Custom type caqIpDownloadAceTosMatchCriteria based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("matchDscp", 2),
          ("matchIpPrec", 3))
    )


_CaqIpDownloadAceTosMatchCriteria_Type.__name__ = "Integer32"
_CaqIpDownloadAceTosMatchCriteria_Object = MibTableColumn
caqIpDownloadAceTosMatchCriteria = _CaqIpDownloadAceTosMatchCriteria_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 2, 1, 16),
    _CaqIpDownloadAceTosMatchCriteria_Type()
)
caqIpDownloadAceTosMatchCriteria.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpDownloadAceTosMatchCriteria.setStatus("current")
if mibBuilder.loadTexts:
    caqIpDownloadAceTosMatchCriteria.setDescription("Indicates what field of Tos octet in the packet header to be matched. 'none' means that there is no need to match the ToS octet. 'matchDscp' means that the DSCP value of packet header need to be matched. If this value is specified, the caqIpDownloadAceDscp object in the same row should have valid value. 'matchIpPrec' means that the IpPrecedence value of packet header need to be matched. If this value is specifed, the caqIpDownloadAceIpPrec object in the same row should have a valid value.")
_CaqIpDownloadAceIpPrec_Type = CaqIpPrecedence
_CaqIpDownloadAceIpPrec_Object = MibTableColumn
caqIpDownloadAceIpPrec = _CaqIpDownloadAceIpPrec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 2, 1, 17),
    _CaqIpDownloadAceIpPrec_Type()
)
caqIpDownloadAceIpPrec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpDownloadAceIpPrec.setStatus("current")
if mibBuilder.loadTexts:
    caqIpDownloadAceIpPrec.setDescription("Specifies the IP precedence value to be matched against. The value of this object is ignored whenever the value of caqIpDownloadAceTosMatchCritial object is not 'matchIpPrec'.")
_CaqIpDownloadAceDscp_Type = Dscp
_CaqIpDownloadAceDscp_Object = MibTableColumn
caqIpDownloadAceDscp = _CaqIpDownloadAceDscp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 2, 1, 18),
    _CaqIpDownloadAceDscp_Type()
)
caqIpDownloadAceDscp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpDownloadAceDscp.setStatus("current")
if mibBuilder.loadTexts:
    caqIpDownloadAceDscp.setDescription("Specifies the Dscp value to be matched against. Packets can be matched to DSCP value from 0 to 63. The value of this object is ignored whenever the value of caqIpDownloadAceTosMatchCritial object is not 'matchDscp'.")


class _CaqIpDnldAcePrtocolMatchCriteria_Type(Integer32):
    """Custom type caqIpDnldAcePrtocolMatchCriteria based on Integer32"""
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
          ("matchIcmpType", 2),
          ("matchIcmpTypeAndCode", 3),
          ("matchEstablished", 4))
    )


_CaqIpDnldAcePrtocolMatchCriteria_Type.__name__ = "Integer32"
_CaqIpDnldAcePrtocolMatchCriteria_Object = MibTableColumn
caqIpDnldAcePrtocolMatchCriteria = _CaqIpDnldAcePrtocolMatchCriteria_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 2, 1, 19),
    _CaqIpDnldAcePrtocolMatchCriteria_Type()
)
caqIpDnldAcePrtocolMatchCriteria.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpDnldAcePrtocolMatchCriteria.setStatus("current")
if mibBuilder.loadTexts:
    caqIpDnldAcePrtocolMatchCriteria.setDescription("Indicates what field in the packet header for ICMP or IGMP or TCP protocol to be matched. 'none' means no comparison is to be done for ICMP/TCP. 'matchIcmpType' means that the Type field of ICMP protocol packet header needs to be matched. If this value is specified, the caqIpDownloadAceIcmpType object in the same row should have a valid value. 'matchIcmpTypeAndCode' means that both the Type and Code fields of ICMP protocol packet header need to be matched. If this value is specified, the caqIpDownloadAceIcmpType and caqIpDownloadAceIcmpCode object in the same row should have valid values. 'matchEstablished' means that a match occurs if the TCP packet has the ACK or RST bits set. The non matching case is that of the intial TCP packet to form a connection.")
_CaqIpDownloadAceIcmpType_Type = Unsigned32
_CaqIpDownloadAceIcmpType_Object = MibTableColumn
caqIpDownloadAceIcmpType = _CaqIpDownloadAceIcmpType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 2, 1, 20),
    _CaqIpDownloadAceIcmpType_Type()
)
caqIpDownloadAceIcmpType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpDownloadAceIcmpType.setStatus("current")
if mibBuilder.loadTexts:
    caqIpDownloadAceIcmpType.setDescription("Indicates the message type of ICMP packets. The type is a number from 0 to 255. The value of this object is ignored whenever the value of caqIpDnldAcePrtocolMatchCriteria object is not 'matchIcmpType' or 'matchIcmpTypeAndCode'.")
_CaqIpDownloadAceIcmpCode_Type = Unsigned32
_CaqIpDownloadAceIcmpCode_Object = MibTableColumn
caqIpDownloadAceIcmpCode = _CaqIpDownloadAceIcmpCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 2, 1, 21),
    _CaqIpDownloadAceIcmpCode_Type()
)
caqIpDownloadAceIcmpCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIpDownloadAceIcmpCode.setStatus("current")
if mibBuilder.loadTexts:
    caqIpDownloadAceIcmpCode.setDescription("Indicates the message code of ICMP packets. The code is a number from 0 to 255. The value of this object is ignored whenever the value of caqIpDnldAcePrtocolMatchCriteria object is not 'matchIcmpTypeAndCode'.")
_CaqIfDownloadAclTable_Object = MibTable
caqIfDownloadAclTable = _CaqIfDownloadAclTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 3)
)
if mibBuilder.loadTexts:
    caqIfDownloadAclTable.setStatus("current")
if mibBuilder.loadTexts:
    caqIfDownloadAclTable.setDescription("This table provides the management information for physical interface where downloaded ACLs are applied.")
_CaqIfDownloadAclEntry_Object = MibTableRow
caqIfDownloadAclEntry = _CaqIfDownloadAclEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 3, 1)
)
caqIfDownloadAclEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (1, "CISCO-CATOS-ACL-QOS-MIB", "caqDownloadAclName"),
)
if mibBuilder.loadTexts:
    caqIfDownloadAclEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqIfDownloadAclEntry.setDescription("An entry is populated for each interface that utilies downloaded ACLs in the device.")


class _CaqIfDownloadAclFeature_Type(Integer32):
    """Custom type caqIfDownloadAclFeature based on Integer32"""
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
        *(("dot1x", 1),
          ("eou", 2),
          ("macAuth", 3),
          ("webAuth", 4))
    )


_CaqIfDownloadAclFeature_Type.__name__ = "Integer32"
_CaqIfDownloadAclFeature_Object = MibTableColumn
caqIfDownloadAclFeature = _CaqIfDownloadAclFeature_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 3, 1, 1),
    _CaqIfDownloadAclFeature_Type()
)
caqIfDownloadAclFeature.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIfDownloadAclFeature.setStatus("current")
if mibBuilder.loadTexts:
    caqIfDownloadAclFeature.setDescription("This object indicates the security feature running at this interface and trigger the download of this ACL. 'dot1x' indicates that the 802.1x feature is running at this interface and trigger the download of this ACL. 'eou' indicates that the Extensible Authentication Protocol over UDP (EOU) feature is running at this interface and trigger the download of this ACL. 'macAuth' indicates that the Mac Authentication Bypass feature is running at this interface and trigger the download of this ACL. 'webAuth' indicates that the Web Authentication feature is running at this interface and trigger the download of this ACL.")
_CaqIfDownloadAclAddressType_Type = InetAddressType
_CaqIfDownloadAclAddressType_Object = MibTableColumn
caqIfDownloadAclAddressType = _CaqIfDownloadAclAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 3, 1, 2),
    _CaqIfDownloadAclAddressType_Type()
)
caqIfDownloadAclAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIfDownloadAclAddressType.setStatus("current")
if mibBuilder.loadTexts:
    caqIfDownloadAclAddressType.setDescription("This object indicates the type of IP address of the host.")
_CaqIfDownloadAclHostAddress_Type = InetAddress
_CaqIfDownloadAclHostAddress_Object = MibTableColumn
caqIfDownloadAclHostAddress = _CaqIfDownloadAclHostAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 3, 1, 3),
    _CaqIfDownloadAclHostAddress_Type()
)
caqIfDownloadAclHostAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIfDownloadAclHostAddress.setStatus("current")
if mibBuilder.loadTexts:
    caqIfDownloadAclHostAddress.setDescription("This object indicates IP address of the host connected to this interface. The type of this address is determined by the value of caqIfDownloadAclAddressType object.")
_CaqIfIpPhoneMapTable_Object = MibTable
caqIfIpPhoneMapTable = _CaqIfIpPhoneMapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 4)
)
if mibBuilder.loadTexts:
    caqIfIpPhoneMapTable.setStatus("current")
if mibBuilder.loadTexts:
    caqIfIpPhoneMapTable.setDescription("This table provides the management information for the mapping of IP Phone to interface that utilizes downloaded ACL.")
_CaqIfIpPhoneMapEntry_Object = MibTableRow
caqIfIpPhoneMapEntry = _CaqIfIpPhoneMapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 4, 1)
)
caqIfIpPhoneMapEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    caqIfIpPhoneMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    caqIfIpPhoneMapEntry.setDescription("An entry is populated for each interface that has an IP Phone connected to and utilizes downloaded ACL.")
_CaqIfIpPhoneAddressType_Type = InetAddressType
_CaqIfIpPhoneAddressType_Object = MibTableColumn
caqIfIpPhoneAddressType = _CaqIfIpPhoneAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 4, 1, 1),
    _CaqIfIpPhoneAddressType_Type()
)
caqIfIpPhoneAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIfIpPhoneAddressType.setStatus("current")
if mibBuilder.loadTexts:
    caqIfIpPhoneAddressType.setDescription("This object indicates the type of IP address of the IP Phone connected to this interface.")
_CaqIfIpPhoneHostAddress_Type = InetAddress
_CaqIfIpPhoneHostAddress_Object = MibTableColumn
caqIfIpPhoneHostAddress = _CaqIfIpPhoneHostAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 1, 10, 4, 1, 2),
    _CaqIfIpPhoneHostAddress_Type()
)
caqIfIpPhoneHostAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caqIfIpPhoneHostAddress.setStatus("current")
if mibBuilder.loadTexts:
    caqIfIpPhoneHostAddress.setDescription("This object indicates the IP address of the IP Phone. The type of this address is determined by the value of the caqIfIpPhoneAddressType object.")
_CaqMIBNotifications_ObjectIdentity = ObjectIdentity
caqMIBNotifications = _CaqMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 2)
)
_CaqMIBConformance_ObjectIdentity = ObjectIdentity
caqMIBConformance = _CaqMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3)
)
_CaqMIBCompliances_ObjectIdentity = ObjectIdentity
caqMIBCompliances = _CaqMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 1)
)
_CaqMIBGroups_ObjectIdentity = ObjectIdentity
caqMIBGroups = _CaqMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2)
)
cseFlowDataEntry.registerAugmentions(
    ("CISCO-CATOS-ACL-QOS-MIB",
     "caqFlowStatsEntry")
)
caqFlowStatsEntry.setIndexNames(*cseFlowDataEntry.getIndexNames())

# Managed Objects groups

caqIfConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 1)
)
caqIfConfigGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqIfTrustStateConfig"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIfCos"))
)
if mibBuilder.loadTexts:
    caqIfConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqIfConfigGroup.setDescription("A collection of objects providing the Qos configuration information at each physical interface on the device.")

caqIfAclConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 2)
)
caqIfAclConfigGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqIfAclBase"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqClassifierMapStatus"))
)
if mibBuilder.loadTexts:
    caqIfAclConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqIfAclConfigGroup.setDescription("A collection of objects providing the ACL information on the device.")

caqAclCpbGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 3)
)
caqAclCpbGroup.setObjects(
    ("CISCO-CATOS-ACL-QOS-MIB", "caqAclCapabilities")
)
if mibBuilder.loadTexts:
    caqAclCpbGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqAclCpbGroup.setDescription("A collection of objects providing the ACL information on the device.")

caqIpAceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 4)
)
caqIpAceGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqIpAceMatchedAction"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpAceProtocolType"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpAceAddrType"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpAceSrcIp"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpAceSrcIpMask"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpAceSrcPortOp"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpAceSrcPort"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpAceSrcPortRange"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpAceDestIp"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpAceDestIpMask"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpAceDestPortOp"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpAceDestPort"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpAceDestPortRange"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpAceTosMatchCriteria"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpAceProtocolMatchCriteria"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpAceIpPrec"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpAceDscp"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpAceIcmpType"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpAceIcmpCode"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpAceIgmpType"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpAceOrderPosition"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpAceBeforePosition"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpAceStatus"))
)
if mibBuilder.loadTexts:
    caqIpAceGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqIpAceGroup.setDescription("A collection of objects providing the IP ACE information.")

caqIpxAceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 5)
)
caqIpxAceGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqIpxAceMatchedAction"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpxAceSrcNet"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpxAceDestMatchCriteria"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpxAceDestNet"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpxAceProtocolType"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpxAceDestNode"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpxAceDestNetMask"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpxAceDestNodeMask"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpxAceOrderPosition"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpxAceBeforePosition"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpxAceStatus"))
)
if mibBuilder.loadTexts:
    caqIpxAceGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqIpxAceGroup.setDescription("A collection of objects providing the IPX ACE information.")

caqMacAceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 6)
)
caqMacAceGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqMacAceMatchedAction"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqMacAceSrcMac"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqMacAceSrcMacMask"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqMacAceDestMac"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqMacAceDestMacMask"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqMacAceEthertype"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqMacAceOrderPosition"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqMacAceBeforePosition"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqMacAceStatus"))
)
if mibBuilder.loadTexts:
    caqMacAceGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqMacAceGroup.setDescription("A collection of objects providing the MAC ACE information.")

caqActionGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 7)
)
caqActionGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqQosActionSelectTrust"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQosActionSelectDscp"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQosActionSelectMicroflow"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQosActionSelectAggregate"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQosActionSelectStatus"))
)
if mibBuilder.loadTexts:
    caqActionGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqActionGroup.setDescription("A collection of objects providing the ACE action information.")

caqPolicingGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 8)
)
caqPolicingGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqFlowPolicerType"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqFlowPolicerExcessRateSupport"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqFlowPolicerNormalRateRequest"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqFlowPolicerNormalRateGrant"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqFlowPolicerBurstSizeRequest"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqFlowPolicerBurstSizeGrant"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqFlowPolicerNormalRateAction"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqFlowPolicerStatus"))
)
if mibBuilder.loadTexts:
    caqPolicingGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqPolicingGroup.setDescription("A collection of objects providing the microflow and aggregate flow configuration.")

caqQosExcessRateGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 9)
)
caqQosExcessRateGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqFlowPolicerExcessRateRequest"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqFlowPolicerExcessRateGrant"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqFlowPolicerExcessRateAction"))
)
if mibBuilder.loadTexts:
    caqQosExcessRateGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqQosExcessRateGroup.setDescription("A collection of objects providing Qos information on excess rate.")

caqQosMappingGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 10)
)
caqQosMappingGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqCosToDscpDscp"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpPrecToDscpDscp"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqDscpMappingCos"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqDscpMappingNRPolicedDscp"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqDscpMappingERPolicedDscp"))
)
if mibBuilder.loadTexts:
    caqQosMappingGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqQosMappingGroup.setDescription("A collection of objects providing Qos mapping information.")

caqQueueAssignmentGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 11)
)
caqQueueAssignmentGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqCosAssignQueueNumber"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqCosAssignThresholdNumber"))
)
if mibBuilder.loadTexts:
    caqQueueAssignmentGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqQueueAssignmentGroup.setDescription("A collection of objects providing the queue assignment information.")

caqQueueGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 12)
)
caqQueueGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqQueueThreshDropAlgorithm"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQueueThreshDropThreshold"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQueueThreshMinWredThreshold"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQueueThreshMaxWredThreshold"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQueueWrrWeight"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQueueBufferSizeRatio"))
)
if mibBuilder.loadTexts:
    caqQueueGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqQueueGroup.setDescription("A collection of objects providing the queue information.")

caqQosBridgedFlowPolicerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 13)
)
caqQosBridgedFlowPolicerGroup.setObjects(
    ("CISCO-CATOS-ACL-QOS-MIB", "caqBridgedFlowEnabled")
)
if mibBuilder.loadTexts:
    caqQosBridgedFlowPolicerGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqQosBridgedFlowPolicerGroup.setDescription("A collection of objects providing the information on bridged packet policing.")

caqQosMacVlanGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 14)
)
caqQosMacVlanGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqMacAddressCpb"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqCosValue"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqCosMacVlanRouterStatus"))
)
if mibBuilder.loadTexts:
    caqQosMacVlanGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqQosMacVlanGroup.setDescription("A collection of objects providing the classification information based on Mac address and vlan.")

caqQosStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 15)
)
caqQosStatsGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqL3PacketsDropByPolicer"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqTosChangedIpPackets"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqCosChangedIpPackets"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqCosChangedNonIpPackets"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqPortStatsDropPkts"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqFlowStatsOutOfProfilePackets"))
)
if mibBuilder.loadTexts:
    caqQosStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqQosStatsGroup.setDescription("A collection of objects providing the QoS statistics information.")

caqSecurityGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 16)
)
caqSecurityGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqSecurityAction"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqSecurityCapture"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqSecurityRedirectPortList"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqSecurityActionStatus"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqSecurityAclCaptureEnable"))
)
if mibBuilder.loadTexts:
    caqSecurityGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    caqSecurityGroup.setDescription("A collection of objects providing the security information.")

caqFlowPolicingCpbGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 17)
)
caqFlowPolicingCpbGroup.setObjects(
    ("CISCO-CATOS-ACL-QOS-MIB", "caqFlowPolicingCpb")
)
if mibBuilder.loadTexts:
    caqFlowPolicingCpbGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqFlowPolicingCpbGroup.setDescription("A collection of object providing the flow policing capability information.")

caqQosStatsGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 18)
)
caqQosStatsGroup2.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqAggPolicerPackets"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqAggPolicerNRExceedPackets"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqAggPolicerERExceedPackets"))
)
if mibBuilder.loadTexts:
    caqQosStatsGroup2.setStatus("current")
if mibBuilder.loadTexts:
    caqQosStatsGroup2.setDescription("A collection of objects providing the QoS statistics information per aggregate policer.")

caqSecurityPBFGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 19)
)
caqSecurityPBFGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqPbfStatus"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqPbfMacAddress"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqAdjDstVlanNumber"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqAdjDstMacAddress"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqAdjSrcMacAddress"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqAdjName"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqAdjMtu"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqAdjHitCount"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqAdjStatus"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqSecurityAdjIndex"))
)
if mibBuilder.loadTexts:
    caqSecurityPBFGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqSecurityPBFGroup.setDescription("A collection of objects providing the PBF configuration and statistics information.")

caqQosExcessBurstGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 20)
)
caqQosExcessBurstGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqFlowPolicerExcessBurstSupport"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqFlowPolicerExcessBurstRequest"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqFlowPolicerExcessBurstGrant"))
)
if mibBuilder.loadTexts:
    caqQosExcessBurstGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqQosExcessBurstGroup.setDescription("A collection of objects providing Qos information on excess burst size.")

caqIfTrustDeviceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 21)
)
caqIfTrustDeviceGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqIfTrustDevice"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIfOperTrustState"))
)
if mibBuilder.loadTexts:
    caqIfTrustDeviceGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqIfTrustDeviceGroup.setDescription("A collection of objects providing the trusted device configuration and operational state.")

caqLoggingGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 22)
)
caqLoggingGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqAclLogMaxFlow"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqAclSecurityLoggingRateLimit"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqAclRouterAclRateLimit"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpFlowVlan"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpFlowIfIndex"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpFlowProtocolType"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpFlowAddrType"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpFlowSrcIp"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpFlowSrcPort"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpFlowDestIp"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpFlowDestPort"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpFlowIcmpType"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpFlowIcmpCode"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpFlowIgmpType"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpFlowArpOpcode"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpFlowArpSrcMacAddr"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpFlowArpHeaderSrcMacAddr"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpFlowPacketsCount"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpFlowLoggingTTL"))
)
if mibBuilder.loadTexts:
    caqLoggingGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqLoggingGroup.setDescription("A collection of objects providing the security logging configuration and statistics.")

caqArpInspGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 23)
)
caqArpInspGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqSecurityArpMacAddress"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqAclArpInspMatchMac"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqAclArpInspAddrValidation"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqArpInspGlobalForwardedPkts"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqArpInspGlobalDroppedPkts"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqRARPForwardedPkts"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqMatchedMacFailedPkts"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqAddrValidationFailedPkts"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqArpInspIpDroppedPkts"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqArpInspForwardedPackets"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqArpInspDroppedPackets"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIfArpInspDropThreshold"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIfArpInspShutdownThreshold"))
)
if mibBuilder.loadTexts:
    caqArpInspGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqArpInspGroup.setDescription("A collection of objects providing the ARP Inspection configuration and statistics.")

caqSecurityRateLimitGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 24)
)
caqSecurityRateLimitGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqSecurityRateLimitFeatures"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqSecurityAclRateLimit"))
)
if mibBuilder.loadTexts:
    caqSecurityRateLimitGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqSecurityRateLimitGroup.setDescription("A collection of objects providing the security acl feature rate limit configuration state.")

caqDscpMutationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 25)
)
caqDscpMutationGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqDscpMutationNewDscp"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqVlanMutationTableId"))
)
if mibBuilder.loadTexts:
    caqDscpMutationGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqDscpMutationGroup.setDescription("A collection of objects providing the DSCP mutation configuration information.")

caqQosDefaultActionGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 26)
)
caqQosDefaultActionGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqQosDefaultTrustState"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQosDefaultDscp"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQosDefaultMicroflow"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQosDefaultAggregate"))
)
if mibBuilder.loadTexts:
    caqQosDefaultActionGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqQosDefaultActionGroup.setDescription("A collection of objects providing the default Qos action configuration on the device.")

caqIfAclConfigGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 27)
)
caqIfAclConfigGroup2.setObjects(
    ("CISCO-CATOS-ACL-QOS-MIB", "caqClassifierMapDirection")
)
if mibBuilder.loadTexts:
    caqIfAclConfigGroup2.setStatus("current")
if mibBuilder.loadTexts:
    caqIfAclConfigGroup2.setDescription("A collection of object providing the additional ACL attachment configuration on the device.")

caqIpEspGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 28)
)
caqIpEspGroup.setObjects(
    ("CISCO-CATOS-ACL-QOS-MIB", "caqIpAceSecurityId")
)
if mibBuilder.loadTexts:
    caqIpEspGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqIpEspGroup.setDescription("A collection of object providing the Ip ESP traffic matching configuration on the device.")

caqDscpRewriteGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 29)
)
caqDscpRewriteGroup.setObjects(
    ("CISCO-CATOS-ACL-QOS-MIB", "caqDscpRewriteEnabled")
)
if mibBuilder.loadTexts:
    caqDscpRewriteGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqDscpRewriteGroup.setDescription("A collection of object providing the configuration of DSCP rewrite feature on the device.")

caqAggPolicerOctetStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 30)
)
caqAggPolicerOctetStatsGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqAggPolicerOctets"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqAggPolicerNRExceedOctets"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqAggPolicerERExceedOctets"))
)
if mibBuilder.loadTexts:
    caqAggPolicerOctetStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqAggPolicerOctetStatsGroup.setDescription("A collection of objects providing the QoS statistics information per aggregate policer in unit of octet.")

caqSecurityGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 31)
)
caqSecurityGroup2.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqSecurityAction"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqSecurityCapture"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqSecurityRedirect2kPortList"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqSecurityActionStatus"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqSecurityAclCaptureEnable"))
)
if mibBuilder.loadTexts:
    caqSecurityGroup2.setStatus("current")
if mibBuilder.loadTexts:
    caqSecurityGroup2.setDescription("A collection of objects providing the security information.")

caqIfSecurityAclConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 32)
)
caqIfSecurityAclConfigGroup.setObjects(
    ("CISCO-CATOS-ACL-QOS-MIB", "caqIfSecurityAclBase")
)
if mibBuilder.loadTexts:
    caqIfSecurityAclConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqIfSecurityAclConfigGroup.setDescription("A collection of objects providing the security ACL information on the device.")

caqIpAceExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 33)
)
caqIpAceExtGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqIpAceSrcGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpAceDestGroup"))
)
if mibBuilder.loadTexts:
    caqIpAceExtGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqIpAceExtGroup.setDescription("A collection of objects providing the source and destination group information to configure IP ACL on the device.")

caqAclHitCountGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 34)
)
caqAclHitCountGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqAclHitCountEnable"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqAceHitCountEnable"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqAceIngressHitCount"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqAceEgressHitCount"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIfAclIngressHitCount"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIfAclEgressHitCount"))
)
if mibBuilder.loadTexts:
    caqAclHitCountGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqAclHitCountGroup.setDescription("A collection of objects providing the ACL hit count configuration and statistics on the device.")

caqMacAceExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 35)
)
caqMacAceExtGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqMacAceMatchCriteria"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqMacAceVlan"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqMacAceCos"))
)
if mibBuilder.loadTexts:
    caqMacAceExtGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqMacAceExtGroup.setDescription("A collection of objects providing addtional matching criteria such as the VLAN, Cos information to configure MAC ACE on the device.")

caqMacPktClassifyVlanGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 36)
)
caqMacPktClassifyVlanGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqMacPktClassifyVlansLow"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqMacPktClassifyVlansHigh"))
)
if mibBuilder.loadTexts:
    caqMacPktClassifyVlanGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqMacPktClassifyVlanGroup.setDescription("A collection of objects providing the VLAN configuration for MAC packet classify feature on the device.")

caqAclFeatureGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 37)
)
caqAclFeatureGroup.setObjects(
    ("CISCO-CATOS-ACL-QOS-MIB", "caqAclFeatureCpb")
)
if mibBuilder.loadTexts:
    caqAclFeatureGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqAclFeatureGroup.setDescription("A collection of object providing what feature related to ACL that the device is capable of.")

caqPortAclHitCountGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 38)
)
caqPortAclHitCountGroup.setObjects(
    ("CISCO-CATOS-ACL-QOS-MIB", "caqAclHitCountPortList")
)
if mibBuilder.loadTexts:
    caqPortAclHitCountGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqPortAclHitCountGroup.setDescription("A collection of object providing the set of physical ports where ACL hit count feature is enabled.")

caqVlanAclHitCountGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 39)
)
caqVlanAclHitCountGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqAclHitCountVlansLow"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqAclHitCountVlansHigh"))
)
if mibBuilder.loadTexts:
    caqVlanAclHitCountGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqVlanAclHitCountGroup.setDescription("A collection of objects providing the set of VLANs where ACL hit count feature is enabled.")

caqQosL3StatsRateGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 40)
)
caqQosL3StatsRateGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqL3PacketsDropByPolicerAveRate"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqTosChangedIpPacketsAveRate"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqCosChangedNonIpPacketsAveRate"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqCosChangedIpPacketsAveRate"))
)
if mibBuilder.loadTexts:
    caqQosL3StatsRateGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqQosL3StatsRateGroup.setDescription("A collection of objects providing the five minute linearly-decayed moving average QoS statistics for Layer 3 traffic.")

caqQosL3StatsPeakGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 41)
)
caqQosL3StatsPeakGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqCosChangedNonIpPacketPeakRate"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqCosChangedIpPacketsPeakRate"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqL3PacketsDropByPolicerPeakRate"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqTosChangedIpPacketsPeakRate"))
)
if mibBuilder.loadTexts:
    caqQosL3StatsPeakGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqQosL3StatsPeakGroup.setDescription("A collection of objects providing the peak rate QoS statistics over past five minute period for Layer 3 traffic.")

caqAggPolicerOctetsRateGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 42)
)
caqAggPolicerOctetsRateGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqAggPolicerOctetsRate"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqAggPolicerNRExceedOctetsRate"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqAggPolicerERExceedOctetsRate"))
)
if mibBuilder.loadTexts:
    caqAggPolicerOctetsRateGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqAggPolicerOctetsRateGroup.setDescription("A collection of objects providing the five minute linearly-decayed octets moving average rate per aggregate policer.")

caqAggPolicerPacketsRateGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 43)
)
caqAggPolicerPacketsRateGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqAggPolicerPacketsRate"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqAggPolicerNRExceedPacketsRate"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqAggPolicerERExceedPacketsRate"))
)
if mibBuilder.loadTexts:
    caqAggPolicerPacketsRateGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqAggPolicerPacketsRateGroup.setDescription("A collection of objects providing the five minute linearly-decayed packets moving average rate per aggregate policer.")

caqAggPolicerOctetsPeakGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 44)
)
caqAggPolicerOctetsPeakGroup.setObjects(
    ("CISCO-CATOS-ACL-QOS-MIB", "caqAggPolicerOctetsPeakRate")
)
if mibBuilder.loadTexts:
    caqAggPolicerOctetsPeakGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqAggPolicerOctetsPeakGroup.setDescription("A collection of objects providing the peak rate of octets over past five minute period per aggregate policer.")

caqAggPolicerPacketsPeakGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 45)
)
caqAggPolicerPacketsPeakGroup.setObjects(
    ("CISCO-CATOS-ACL-QOS-MIB", "caqAggPolicerPacketsPeakRate")
)
if mibBuilder.loadTexts:
    caqAggPolicerPacketsPeakGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqAggPolicerPacketsPeakGroup.setDescription("A collection of objects providing the peak rate of packets over past five minute period per aggregate policer.")

caqQosPortRateGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 46)
)
caqQosPortRateGroup.setObjects(
    ("CISCO-CATOS-ACL-QOS-MIB", "caqPortStatsDropPktsAveRate")
)
if mibBuilder.loadTexts:
    caqQosPortRateGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqQosPortRateGroup.setDescription("A collection of object providing the five minute linearly-decayed packets drop rate per interface.")

caqQosPortPeakGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 47)
)
caqQosPortPeakGroup.setObjects(
    ("CISCO-CATOS-ACL-QOS-MIB", "caqPortStatsDropPktsPeakRate")
)
if mibBuilder.loadTexts:
    caqQosPortPeakGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqQosPortPeakGroup.setDescription("A collection of object providing the peak rate of packets over past five minute period per interface.")

caqSecurityActionDnldAceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 48)
)
caqSecurityActionDnldAceGroup.setObjects(
    ("CISCO-CATOS-ACL-QOS-MIB", "caqSecurityDownloadedAceFeature")
)
if mibBuilder.loadTexts:
    caqSecurityActionDnldAceGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqSecurityActionDnldAceGroup.setDescription("A collection of object providing feature type of downloaded ACE.")

caqSecurityDownloadAclInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 49)
)
caqSecurityDownloadAclInfoGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqDownloadAclUserCount"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqDownloadAclDownloadTime"))
)
if mibBuilder.loadTexts:
    caqSecurityDownloadAclInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqSecurityDownloadAclInfoGroup.setDescription("A collection of object providing downloaded ACL information.")

caqSecurityDownloadIpAceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 50)
)
caqSecurityDownloadIpAceGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqIpDownloadAceMatchedAction"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpDownloadAceProtocolType"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpDownloadAceAddrType"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpDownloadAceSrcIp"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpDownloadAceSrcIpMask"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpDownloadAceSrcPortOp"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpDownloadAceSrcPort"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpDownloadAceSrcPortRange"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpDownloadAceDestIp"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpDownloadAceDestIpMask"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpDownloadAceDestPortOp"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpDownloadAceDestPort"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpDownloadAceDestPortRange"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpDownloadAceTosMatchCriteria"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpDownloadAceIpPrec"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpDownloadAceDscp"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpDnldAcePrtocolMatchCriteria"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpDownloadAceIcmpType"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpDownloadAceIcmpCode"))
)
if mibBuilder.loadTexts:
    caqSecurityDownloadIpAceGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqSecurityDownloadIpAceGroup.setDescription("A collection of object providing download IP ACE information.")

caqIfDownloadAclMapGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 51)
)
caqIfDownloadAclMapGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqIfDownloadAclFeature"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIfDownloadAclAddressType"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIfDownloadAclHostAddress"))
)
if mibBuilder.loadTexts:
    caqIfDownloadAclMapGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqIfDownloadAclMapGroup.setDescription("A collection of object providing mapping information of downloaded ACL to capable interface.")

caqIfIpPhoneMapGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 52)
)
caqIfIpPhoneMapGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqIfIpPhoneAddressType"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIfIpPhoneHostAddress"))
)
if mibBuilder.loadTexts:
    caqIfIpPhoneMapGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqIfIpPhoneMapGroup.setDescription("A collection of object providing mapping information of IP phone to capable interface where downloaded ACL is utilized.")

caqIpAceTypeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 53)
)
caqIpAceTypeGroup.setObjects(
    ("CISCO-CATOS-ACL-QOS-MIB", "caqIpAceType")
)
if mibBuilder.loadTexts:
    caqIpAceTypeGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqIpAceTypeGroup.setDescription("A collection of object providing the type of an Ip ACE.")

caqIpOperClassifierGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 54)
)
caqIpOperClassifierGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqIpOperAclName"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpOperAclMapSource"))
)
if mibBuilder.loadTexts:
    caqIpOperClassifierGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqIpOperClassifierGroup.setDescription("A collection of objects provides the operational mapping of IP ACLs to each applicable interface.")

caqDownloadClassifierGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 55)
)
caqDownloadClassifierGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqDownloadClassifierAclName"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqDownloadMapSource"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqDownloadAclType"))
)
if mibBuilder.loadTexts:
    caqDownloadClassifierGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqDownloadClassifierGroup.setDescription("A collection of objects provides the mapping of ACLs to each applicable interface downloaded by security features.")

caqArpLoggingSourceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 2, 56)
)
caqArpLoggingSourceGroup.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqIpFlowArpLoggingSource"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpFlowArpAclName"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpFlowArpAceNumber"))
)
if mibBuilder.loadTexts:
    caqArpLoggingSourceGroup.setStatus("current")
if mibBuilder.loadTexts:
    caqArpLoggingSourceGroup.setDescription("A collection of objects provides the logging source of ARP flow.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

caqMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 1, 1)
)
caqMIBCompliance.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqIfConfigGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqAclCpbGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqFlowPolicingCpbGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQueueAssignmentGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQueueGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQosStatsGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQosMappingGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIfAclConfigGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpAceGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpxAceGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqMacAceGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqPolicingGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqActionGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqSecurityGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQosBridgedFlowPolicerGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQosMacVlanGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQosExcessRateGroup"))
)
if mibBuilder.loadTexts:
    caqMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    caqMIBCompliance.setDescription("The compliance statement for the CISCO-CATOS-ACL-QOS-MIB.")

caqMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 1, 2)
)
caqMIBCompliance2.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqIfConfigGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqAclCpbGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqFlowPolicingCpbGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQueueAssignmentGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQueueGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQosStatsGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQosMappingGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIfAclConfigGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpAceGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpxAceGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqMacAceGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqPolicingGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqActionGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqSecurityGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQosBridgedFlowPolicerGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQosMacVlanGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqLoggingGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqArpInspGroup"))
)
if mibBuilder.loadTexts:
    caqMIBCompliance2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    caqMIBCompliance2.setDescription("The compliance statement for the CISCO-CATOS-ACL-QOS-MIB.")

caqMIBCompliance3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 1, 3)
)
caqMIBCompliance3.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqIfConfigGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqAclCpbGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqFlowPolicingCpbGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQueueAssignmentGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQueueGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQosStatsGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQosMappingGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIfAclConfigGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpAceGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpxAceGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqMacAceGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqPolicingGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqActionGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqSecurityGroup2"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQosBridgedFlowPolicerGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQosMacVlanGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqLoggingGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqArpInspGroup"))
)
if mibBuilder.loadTexts:
    caqMIBCompliance3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    caqMIBCompliance3.setDescription("The compliance statement for the CISCO-CATOS-ACL-QOS-MIB.")

caqMIBCompliance4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 179, 3, 1, 4)
)
caqMIBCompliance4.setObjects(
      *(("CISCO-CATOS-ACL-QOS-MIB", "caqIfConfigGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqAclCpbGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqFlowPolicingCpbGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQueueAssignmentGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQueueGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQosStatsGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQosMappingGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIfAclConfigGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpAceGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpxAceGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqMacAceGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqPolicingGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqActionGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqSecurityGroup2"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQosBridgedFlowPolicerGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQosMacVlanGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqLoggingGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqArpInspGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQosStatsGroup2"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqSecurityPBFGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQosExcessBurstGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIfTrustDeviceGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqSecurityRateLimitGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqDscpMutationGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqQosDefaultActionGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIfAclConfigGroup2"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpEspGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqDscpRewriteGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqAggPolicerOctetStatsGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIfSecurityAclConfigGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqIpAceExtGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqAclHitCountGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqMacAceExtGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqMacPktClassifyVlanGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqAclFeatureGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqPortAclHitCountGroup"),
        ("CISCO-CATOS-ACL-QOS-MIB", "caqVlanAclHitCountGroup"))
)
if mibBuilder.loadTexts:
    caqMIBCompliance4.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caqMIBCompliance4.setDescription("The compliance statement for the CISCO-CATOS-ACL-QOS-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CATOS-ACL-QOS-MIB",
    **{"CaqAclName": CaqAclName,
       "CaqPolicerName": CaqPolicerName,
       "CaqPolicerNameOrEmpty": CaqPolicerNameOrEmpty,
       "CaqAdjacencyName": CaqAdjacencyName,
       "CaqDirection": CaqDirection,
       "CaqIpPrecedence": CaqIpPrecedence,
       "CaqQueueNumber": CaqQueueNumber,
       "CaqThresholdNumber": CaqThresholdNumber,
       "CaqHitCountAclType": CaqHitCountAclType,
       "ciscoCatOSAclQosMIB": ciscoCatOSAclQosMIB,
       "ciscoCatOSAclQosMIBObjects": ciscoCatOSAclQosMIBObjects,
       "caqGlobalObjects": caqGlobalObjects,
       "caqCosToDscpTable": caqCosToDscpTable,
       "caqCosToDscpEntry": caqCosToDscpEntry,
       "caqCosToDscpCos": caqCosToDscpCos,
       "caqCosToDscpDscp": caqCosToDscpDscp,
       "caqIpPrecToDscpTable": caqIpPrecToDscpTable,
       "caqIpPrecToDscpEntry": caqIpPrecToDscpEntry,
       "caqIpPrecToDscpIpPrec": caqIpPrecToDscpIpPrec,
       "caqIpPrecToDscpDscp": caqIpPrecToDscpDscp,
       "caqDscpMappingTable": caqDscpMappingTable,
       "caqDscpMappingEntry": caqDscpMappingEntry,
       "caqDscpMappingDscp": caqDscpMappingDscp,
       "caqDscpMappingCos": caqDscpMappingCos,
       "caqDscpMappingNRPolicedDscp": caqDscpMappingNRPolicedDscp,
       "caqDscpMappingERPolicedDscp": caqDscpMappingERPolicedDscp,
       "caqCosAssignmentTable": caqCosAssignmentTable,
       "caqCosAssignmentEntry": caqCosAssignmentEntry,
       "caqCosAssignQueueType": caqCosAssignQueueType,
       "caqCosAssignCos": caqCosAssignCos,
       "caqCosAssignQueueNumber": caqCosAssignQueueNumber,
       "caqCosAssignThresholdNumber": caqCosAssignThresholdNumber,
       "caqQueueThresholdTable": caqQueueThresholdTable,
       "caqQueueThresholdEntry": caqQueueThresholdEntry,
       "caqQueueThreshQueueType": caqQueueThreshQueueType,
       "caqQueueThreshQueueIndex": caqQueueThreshQueueIndex,
       "caqQueueThreshThresholdIndex": caqQueueThreshThresholdIndex,
       "caqQueueThreshDropAlgorithm": caqQueueThreshDropAlgorithm,
       "caqQueueThreshDropThreshold": caqQueueThreshDropThreshold,
       "caqQueueThreshMinWredThreshold": caqQueueThreshMinWredThreshold,
       "caqQueueThreshMaxWredThreshold": caqQueueThreshMaxWredThreshold,
       "caqQueueTable": caqQueueTable,
       "caqQueueEntry": caqQueueEntry,
       "caqQueueDirection": caqQueueDirection,
       "caqQueueType": caqQueueType,
       "caqQueueNumber": caqQueueNumber,
       "caqQueueWrrWeight": caqQueueWrrWeight,
       "caqQueueBufferSizeRatio": caqQueueBufferSizeRatio,
       "caqDscpMutationMapTable": caqDscpMutationMapTable,
       "caqDscpMutationMapEntry": caqDscpMutationMapEntry,
       "caqDscpMutationTableId": caqDscpMutationTableId,
       "caqDscpMutationOldDscp": caqDscpMutationOldDscp,
       "caqDscpMutationNewDscp": caqDscpMutationNewDscp,
       "caqVlanMutationIdMapTable": caqVlanMutationIdMapTable,
       "caqVlanMutationIdMapEntry": caqVlanMutationIdMapEntry,
       "caqVlanMutationIndex": caqVlanMutationIndex,
       "caqVlanMutationTableId": caqVlanMutationTableId,
       "caqDscpRewriteEnabled": caqDscpRewriteEnabled,
       "caqMacPktClassifyVlansLow": caqMacPktClassifyVlansLow,
       "caqMacPktClassifyVlansHigh": caqMacPktClassifyVlansHigh,
       "caqInterfaceObjects": caqInterfaceObjects,
       "caqIfConfigTable": caqIfConfigTable,
       "caqIfConfigEntry": caqIfConfigEntry,
       "caqIfCos": caqIfCos,
       "caqIfTrustStateConfig": caqIfTrustStateConfig,
       "caqIfAclBase": caqIfAclBase,
       "caqIfTrustDevice": caqIfTrustDevice,
       "caqIfOperTrustState": caqIfOperTrustState,
       "caqClassifierTable": caqClassifierTable,
       "caqClassifierEntry": caqClassifierEntry,
       "caqClassifierAclType": caqClassifierAclType,
       "caqClassifierAclName": caqClassifierAclName,
       "caqClassifierMapStatus": caqClassifierMapStatus,
       "caqClassifierMapDirection": caqClassifierMapDirection,
       "caqIfSecurityAclConfigTable": caqIfSecurityAclConfigTable,
       "caqIfSecurityAclConfigEntry": caqIfSecurityAclConfigEntry,
       "caqIfSecurityAclBase": caqIfSecurityAclBase,
       "caqIpOperClassifierTable": caqIpOperClassifierTable,
       "caqIpOperClassifierEntry": caqIpOperClassifierEntry,
       "caqIpOperAclFeature": caqIpOperAclFeature,
       "caqIpOperAclName": caqIpOperAclName,
       "caqIpOperAclMapSource": caqIpOperAclMapSource,
       "caqDownloadClassifierTable": caqDownloadClassifierTable,
       "caqDownloadClassifierEntry": caqDownloadClassifierEntry,
       "caqDownloadAclFeature": caqDownloadAclFeature,
       "caqDownloadClassifierAclName": caqDownloadClassifierAclName,
       "caqDownloadMapSource": caqDownloadMapSource,
       "caqDownloadAclType": caqDownloadAclType,
       "caqAclObjects": caqAclObjects,
       "caqAclCapabilities": caqAclCapabilities,
       "caqIpAceTable": caqIpAceTable,
       "caqIpAceEntry": caqIpAceEntry,
       "caqIpAceFeature": caqIpAceFeature,
       "caqIpAclName": caqIpAclName,
       "caqIpAceIndex": caqIpAceIndex,
       "caqIpAceMatchedAction": caqIpAceMatchedAction,
       "caqIpAceProtocolType": caqIpAceProtocolType,
       "caqIpAceAddrType": caqIpAceAddrType,
       "caqIpAceSrcIp": caqIpAceSrcIp,
       "caqIpAceSrcIpMask": caqIpAceSrcIpMask,
       "caqIpAceSrcPortOp": caqIpAceSrcPortOp,
       "caqIpAceSrcPort": caqIpAceSrcPort,
       "caqIpAceSrcPortRange": caqIpAceSrcPortRange,
       "caqIpAceDestIp": caqIpAceDestIp,
       "caqIpAceDestIpMask": caqIpAceDestIpMask,
       "caqIpAceDestPortOp": caqIpAceDestPortOp,
       "caqIpAceDestPort": caqIpAceDestPort,
       "caqIpAceDestPortRange": caqIpAceDestPortRange,
       "caqIpAceTosMatchCriteria": caqIpAceTosMatchCriteria,
       "caqIpAceIpPrec": caqIpAceIpPrec,
       "caqIpAceDscp": caqIpAceDscp,
       "caqIpAceProtocolMatchCriteria": caqIpAceProtocolMatchCriteria,
       "caqIpAceIcmpType": caqIpAceIcmpType,
       "caqIpAceIcmpCode": caqIpAceIcmpCode,
       "caqIpAceIgmpType": caqIpAceIgmpType,
       "caqIpAceOrderPosition": caqIpAceOrderPosition,
       "caqIpAceBeforePosition": caqIpAceBeforePosition,
       "caqIpAceStatus": caqIpAceStatus,
       "caqIpAceSecurityId": caqIpAceSecurityId,
       "caqIpAceSrcGroup": caqIpAceSrcGroup,
       "caqIpAceDestGroup": caqIpAceDestGroup,
       "caqIpAceType": caqIpAceType,
       "caqIpxAceTable": caqIpxAceTable,
       "caqIpxAceEntry": caqIpxAceEntry,
       "caqIpxAceFeature": caqIpxAceFeature,
       "caqIpxAclName": caqIpxAclName,
       "caqIpxAceIndex": caqIpxAceIndex,
       "caqIpxAceMatchedAction": caqIpxAceMatchedAction,
       "caqIpxAceSrcNet": caqIpxAceSrcNet,
       "caqIpxAceDestMatchCriteria": caqIpxAceDestMatchCriteria,
       "caqIpxAceProtocolType": caqIpxAceProtocolType,
       "caqIpxAceDestNet": caqIpxAceDestNet,
       "caqIpxAceDestNode": caqIpxAceDestNode,
       "caqIpxAceDestNetMask": caqIpxAceDestNetMask,
       "caqIpxAceDestNodeMask": caqIpxAceDestNodeMask,
       "caqIpxAceOrderPosition": caqIpxAceOrderPosition,
       "caqIpxAceBeforePosition": caqIpxAceBeforePosition,
       "caqIpxAceStatus": caqIpxAceStatus,
       "caqMacAceTable": caqMacAceTable,
       "caqMacAceEntry": caqMacAceEntry,
       "caqMacAceFeature": caqMacAceFeature,
       "caqMacAclName": caqMacAclName,
       "caqMacAceIndex": caqMacAceIndex,
       "caqMacAceMatchedAction": caqMacAceMatchedAction,
       "caqMacAceSrcMac": caqMacAceSrcMac,
       "caqMacAceSrcMacMask": caqMacAceSrcMacMask,
       "caqMacAceDestMac": caqMacAceDestMac,
       "caqMacAceDestMacMask": caqMacAceDestMacMask,
       "caqMacAceEthertype": caqMacAceEthertype,
       "caqMacAceOrderPosition": caqMacAceOrderPosition,
       "caqMacAceBeforePosition": caqMacAceBeforePosition,
       "caqMacAceStatus": caqMacAceStatus,
       "caqMacAceMatchCriteria": caqMacAceMatchCriteria,
       "caqMacAceCos": caqMacAceCos,
       "caqMacAceVlan": caqMacAceVlan,
       "caqFlowPolicingCpb": caqFlowPolicingCpb,
       "caqQosActionSelectTable": caqQosActionSelectTable,
       "caqQosActionSelectEntry": caqQosActionSelectEntry,
       "caqQosActionSelectIndex": caqQosActionSelectIndex,
       "caqQosActionSelectTrust": caqQosActionSelectTrust,
       "caqQosActionSelectDscp": caqQosActionSelectDscp,
       "caqQosActionSelectMicroflow": caqQosActionSelectMicroflow,
       "caqQosActionSelectAggregate": caqQosActionSelectAggregate,
       "caqQosActionSelectStatus": caqQosActionSelectStatus,
       "caqFlowPolicerExcessRateSupport": caqFlowPolicerExcessRateSupport,
       "caqFlowPolicerTable": caqFlowPolicerTable,
       "caqFlowPolicerEntry": caqFlowPolicerEntry,
       "caqFlowPolicerName": caqFlowPolicerName,
       "caqFlowPolicerType": caqFlowPolicerType,
       "caqFlowPolicerNormalRateRequest": caqFlowPolicerNormalRateRequest,
       "caqFlowPolicerNormalRateGrant": caqFlowPolicerNormalRateGrant,
       "caqFlowPolicerNormalRateAction": caqFlowPolicerNormalRateAction,
       "caqFlowPolicerExcessRateRequest": caqFlowPolicerExcessRateRequest,
       "caqFlowPolicerExcessRateGrant": caqFlowPolicerExcessRateGrant,
       "caqFlowPolicerExcessRateAction": caqFlowPolicerExcessRateAction,
       "caqFlowPolicerBurstSizeRequest": caqFlowPolicerBurstSizeRequest,
       "caqFlowPolicerBurstSizeGrant": caqFlowPolicerBurstSizeGrant,
       "caqFlowPolicerStatus": caqFlowPolicerStatus,
       "caqFlowPolicerExcessBurstRequest": caqFlowPolicerExcessBurstRequest,
       "caqFlowPolicerExcessBurstGrant": caqFlowPolicerExcessBurstGrant,
       "caqSecurityActionTable": caqSecurityActionTable,
       "caqSecurityActionEntry": caqSecurityActionEntry,
       "caqSecurityActionIndex": caqSecurityActionIndex,
       "caqSecurityAction": caqSecurityAction,
       "caqSecurityRedirectPortList": caqSecurityRedirectPortList,
       "caqSecurityCapture": caqSecurityCapture,
       "caqSecurityActionStatus": caqSecurityActionStatus,
       "caqSecurityAdjIndex": caqSecurityAdjIndex,
       "caqSecurityArpMacAddress": caqSecurityArpMacAddress,
       "caqSecurityRedirect2kPortList": caqSecurityRedirect2kPortList,
       "caqSecurityDownloadedAceFeature": caqSecurityDownloadedAceFeature,
       "caqSecurityAclCaptureIfTable": caqSecurityAclCaptureIfTable,
       "caqSecurityAclCaptureIfEntry": caqSecurityAclCaptureIfEntry,
       "caqSecurityAclCaptureEnable": caqSecurityAclCaptureEnable,
       "caqFlowPolicerExcessBurstSupport": caqFlowPolicerExcessBurstSupport,
       "caqSecurityRateLimitFeatures": caqSecurityRateLimitFeatures,
       "caqSecurityAclRateLimit": caqSecurityAclRateLimit,
       "caqQosDefaultActionTable": caqQosDefaultActionTable,
       "caqQosDefaultActionEntry": caqQosDefaultActionEntry,
       "caqQosTrafficDirection": caqQosTrafficDirection,
       "caqQosTrafficType": caqQosTrafficType,
       "caqQosDefaultTrustState": caqQosDefaultTrustState,
       "caqQosDefaultDscp": caqQosDefaultDscp,
       "caqQosDefaultMicroflow": caqQosDefaultMicroflow,
       "caqQosDefaultAggregate": caqQosDefaultAggregate,
       "caqAclFeatureCpb": caqAclFeatureCpb,
       "caqQosStatsObjects": caqQosStatsObjects,
       "caqL3PacketsDropByPolicer": caqL3PacketsDropByPolicer,
       "caqTosChangedIpPackets": caqTosChangedIpPackets,
       "caqCosChangedIpPackets": caqCosChangedIpPackets,
       "caqCosChangedNonIpPackets": caqCosChangedNonIpPackets,
       "caqPortStatsTable": caqPortStatsTable,
       "caqPortStatsEntry": caqPortStatsEntry,
       "caqPortStatsDirection": caqPortStatsDirection,
       "caqPortStatsQueueNumber": caqPortStatsQueueNumber,
       "caqPortStatsThresholdNumber": caqPortStatsThresholdNumber,
       "caqPortStatsDropPkts": caqPortStatsDropPkts,
       "caqPortStatsDropPktsAveRate": caqPortStatsDropPktsAveRate,
       "caqPortStatsDropPktsPeakRate": caqPortStatsDropPktsPeakRate,
       "caqFlowStatsTable": caqFlowStatsTable,
       "caqFlowStatsEntry": caqFlowStatsEntry,
       "caqFlowStatsOutOfProfilePackets": caqFlowStatsOutOfProfilePackets,
       "caqAggPolicerStatsTable": caqAggPolicerStatsTable,
       "caqAggPolicerStatsEntry": caqAggPolicerStatsEntry,
       "caqAggPolicerName": caqAggPolicerName,
       "caqAggPolicerPackets": caqAggPolicerPackets,
       "caqAggPolicerNRExceedPackets": caqAggPolicerNRExceedPackets,
       "caqAggPolicerERExceedPackets": caqAggPolicerERExceedPackets,
       "caqAggPolicerOctets": caqAggPolicerOctets,
       "caqAggPolicerNRExceedOctets": caqAggPolicerNRExceedOctets,
       "caqAggPolicerERExceedOctets": caqAggPolicerERExceedOctets,
       "caqAggPolicerOctetsRate": caqAggPolicerOctetsRate,
       "caqAggPolicerNRExceedOctetsRate": caqAggPolicerNRExceedOctetsRate,
       "caqAggPolicerERExceedOctetsRate": caqAggPolicerERExceedOctetsRate,
       "caqAggPolicerOctetsPeakRate": caqAggPolicerOctetsPeakRate,
       "caqAggPolicerPacketsRate": caqAggPolicerPacketsRate,
       "caqAggPolicerNRExceedPacketsRate": caqAggPolicerNRExceedPacketsRate,
       "caqAggPolicerERExceedPacketsRate": caqAggPolicerERExceedPacketsRate,
       "caqAggPolicerPacketsPeakRate": caqAggPolicerPacketsPeakRate,
       "caqL3PacketsDropByPolicerAveRate": caqL3PacketsDropByPolicerAveRate,
       "caqL3PacketsDropByPolicerPeakRate": caqL3PacketsDropByPolicerPeakRate,
       "caqTosChangedIpPacketsAveRate": caqTosChangedIpPacketsAveRate,
       "caqTosChangedIpPacketsPeakRate": caqTosChangedIpPacketsPeakRate,
       "caqCosChangedIpPacketsAveRate": caqCosChangedIpPacketsAveRate,
       "caqCosChangedIpPacketsPeakRate": caqCosChangedIpPacketsPeakRate,
       "caqCosChangedNonIpPacketsAveRate": caqCosChangedNonIpPacketsAveRate,
       "caqCosChangedNonIpPacketPeakRate": caqCosChangedNonIpPacketPeakRate,
       "caqExtObjects": caqExtObjects,
       "caqBridgedPolicerTable": caqBridgedPolicerTable,
       "caqBridgedPolicerEntry": caqBridgedPolicerEntry,
       "caqBridgedFlowVlanIndex": caqBridgedFlowVlanIndex,
       "caqBridgedFlowEnabled": caqBridgedFlowEnabled,
       "caqCosMacVlanRouterTable": caqCosMacVlanRouterTable,
       "caqCosMacVlanRouterEntry": caqCosMacVlanRouterEntry,
       "caqCosMacAddress": caqCosMacAddress,
       "caqCosVlanNumber": caqCosVlanNumber,
       "caqMacAddressCpb": caqMacAddressCpb,
       "caqCosValue": caqCosValue,
       "caqCosMacVlanRouterStatus": caqCosMacVlanRouterStatus,
       "caqPbfObjects": caqPbfObjects,
       "caqPbfStatus": caqPbfStatus,
       "caqPbfMacAddress": caqPbfMacAddress,
       "caqAdjacencyTable": caqAdjacencyTable,
       "caqAdjacencyEntry": caqAdjacencyEntry,
       "caqAdjIndex": caqAdjIndex,
       "caqAdjDstVlanNumber": caqAdjDstVlanNumber,
       "caqAdjDstMacAddress": caqAdjDstMacAddress,
       "caqAdjSrcMacAddress": caqAdjSrcMacAddress,
       "caqAdjName": caqAdjName,
       "caqAdjMtu": caqAdjMtu,
       "caqAdjHitCount": caqAdjHitCount,
       "caqAdjStatus": caqAdjStatus,
       "caqLoggingObjects": caqLoggingObjects,
       "caqAclLogMaxFlow": caqAclLogMaxFlow,
       "caqAclSecurityLoggingRateLimit": caqAclSecurityLoggingRateLimit,
       "caqAclRouterAclRateLimit": caqAclRouterAclRateLimit,
       "caqIpFlowLoggingTable": caqIpFlowLoggingTable,
       "caqIpFlowLoggingEntry": caqIpFlowLoggingEntry,
       "caqIpFlowLoggingIndex": caqIpFlowLoggingIndex,
       "caqIpFlowVlan": caqIpFlowVlan,
       "caqIpFlowIfIndex": caqIpFlowIfIndex,
       "caqIpFlowProtocolType": caqIpFlowProtocolType,
       "caqIpFlowAddrType": caqIpFlowAddrType,
       "caqIpFlowSrcIp": caqIpFlowSrcIp,
       "caqIpFlowSrcPort": caqIpFlowSrcPort,
       "caqIpFlowDestIp": caqIpFlowDestIp,
       "caqIpFlowDestPort": caqIpFlowDestPort,
       "caqIpFlowIcmpType": caqIpFlowIcmpType,
       "caqIpFlowIcmpCode": caqIpFlowIcmpCode,
       "caqIpFlowIgmpType": caqIpFlowIgmpType,
       "caqIpFlowArpOpcode": caqIpFlowArpOpcode,
       "caqIpFlowArpSrcMacAddr": caqIpFlowArpSrcMacAddr,
       "caqIpFlowArpHeaderSrcMacAddr": caqIpFlowArpHeaderSrcMacAddr,
       "caqIpFlowPacketsCount": caqIpFlowPacketsCount,
       "caqIpFlowLoggingTTL": caqIpFlowLoggingTTL,
       "caqIpFlowArpLoggingSource": caqIpFlowArpLoggingSource,
       "caqIpFlowArpAclName": caqIpFlowArpAclName,
       "caqIpFlowArpAceNumber": caqIpFlowArpAceNumber,
       "caqArpInspObjects": caqArpInspObjects,
       "caqAclArpInspMatchMac": caqAclArpInspMatchMac,
       "caqAclArpInspAddrValidation": caqAclArpInspAddrValidation,
       "caqArpInspGlobalForwardedPkts": caqArpInspGlobalForwardedPkts,
       "caqArpInspGlobalDroppedPkts": caqArpInspGlobalDroppedPkts,
       "caqRARPForwardedPkts": caqRARPForwardedPkts,
       "caqMatchedMacFailedPkts": caqMatchedMacFailedPkts,
       "caqAddrValidationFailedPkts": caqAddrValidationFailedPkts,
       "caqArpInspIpDroppedPkts": caqArpInspIpDroppedPkts,
       "caqArpInspStatsTable": caqArpInspStatsTable,
       "caqArpInspStatsEntry": caqArpInspStatsEntry,
       "caqArpInspAclName": caqArpInspAclName,
       "caqArpInspForwardedPackets": caqArpInspForwardedPackets,
       "caqArpInspDroppedPackets": caqArpInspDroppedPackets,
       "caqIfArpInspConfigTable": caqIfArpInspConfigTable,
       "caqIfArpInspConfigEntry": caqIfArpInspConfigEntry,
       "caqIfArpInspDropThreshold": caqIfArpInspDropThreshold,
       "caqIfArpInspShutdownThreshold": caqIfArpInspShutdownThreshold,
       "caqAclHitCountObjects": caqAclHitCountObjects,
       "caqAclHitCountVlansLow": caqAclHitCountVlansLow,
       "caqAclHitCountVlansHigh": caqAclHitCountVlansHigh,
       "caqAclHitCountPortList": caqAclHitCountPortList,
       "caqAclHitCountTable": caqAclHitCountTable,
       "caqAclHitCountEntry": caqAclHitCountEntry,
       "caqAclHitCountAclType": caqAclHitCountAclType,
       "caqAclHitCountAclName": caqAclHitCountAclName,
       "caqAclHitCountEnable": caqAclHitCountEnable,
       "caqAceHitCountTable": caqAceHitCountTable,
       "caqAceHitCountEntry": caqAceHitCountEntry,
       "caqAceHitCountAclType": caqAceHitCountAclType,
       "caqAceHitCountAclName": caqAceHitCountAclName,
       "caqAceHitCountAceIndex": caqAceHitCountAceIndex,
       "caqAceHitCountEnable": caqAceHitCountEnable,
       "caqAceIngressHitCount": caqAceIngressHitCount,
       "caqAceEgressHitCount": caqAceEgressHitCount,
       "caqIfAclHitCountTable": caqIfAclHitCountTable,
       "caqIfAclHitCountEntry": caqIfAclHitCountEntry,
       "caqIfAclHitCountAclType": caqIfAclHitCountAclType,
       "caqIfAclHitCountAclName": caqIfAclHitCountAclName,
       "caqIfAclHitCountAceIndex": caqIfAclHitCountAceIndex,
       "caqIfAclIngressHitCount": caqIfAclIngressHitCount,
       "caqIfAclEgressHitCount": caqIfAclEgressHitCount,
       "caqDownloadAclObjects": caqDownloadAclObjects,
       "caqDownloadAclInfoTable": caqDownloadAclInfoTable,
       "caqDownloadAclInfoEntry": caqDownloadAclInfoEntry,
       "caqDownloadAclName": caqDownloadAclName,
       "caqDownloadAclUserCount": caqDownloadAclUserCount,
       "caqDownloadAclDownloadTime": caqDownloadAclDownloadTime,
       "caqIpDownloadAceTable": caqIpDownloadAceTable,
       "caqIpDownloadAceEntry": caqIpDownloadAceEntry,
       "caqIpDownloadAclName": caqIpDownloadAclName,
       "caqIpDownloadAceIndex": caqIpDownloadAceIndex,
       "caqIpDownloadAceMatchedAction": caqIpDownloadAceMatchedAction,
       "caqIpDownloadAceProtocolType": caqIpDownloadAceProtocolType,
       "caqIpDownloadAceAddrType": caqIpDownloadAceAddrType,
       "caqIpDownloadAceSrcIp": caqIpDownloadAceSrcIp,
       "caqIpDownloadAceSrcIpMask": caqIpDownloadAceSrcIpMask,
       "caqIpDownloadAceSrcPortOp": caqIpDownloadAceSrcPortOp,
       "caqIpDownloadAceSrcPort": caqIpDownloadAceSrcPort,
       "caqIpDownloadAceSrcPortRange": caqIpDownloadAceSrcPortRange,
       "caqIpDownloadAceDestIp": caqIpDownloadAceDestIp,
       "caqIpDownloadAceDestIpMask": caqIpDownloadAceDestIpMask,
       "caqIpDownloadAceDestPortOp": caqIpDownloadAceDestPortOp,
       "caqIpDownloadAceDestPort": caqIpDownloadAceDestPort,
       "caqIpDownloadAceDestPortRange": caqIpDownloadAceDestPortRange,
       "caqIpDownloadAceTosMatchCriteria": caqIpDownloadAceTosMatchCriteria,
       "caqIpDownloadAceIpPrec": caqIpDownloadAceIpPrec,
       "caqIpDownloadAceDscp": caqIpDownloadAceDscp,
       "caqIpDnldAcePrtocolMatchCriteria": caqIpDnldAcePrtocolMatchCriteria,
       "caqIpDownloadAceIcmpType": caqIpDownloadAceIcmpType,
       "caqIpDownloadAceIcmpCode": caqIpDownloadAceIcmpCode,
       "caqIfDownloadAclTable": caqIfDownloadAclTable,
       "caqIfDownloadAclEntry": caqIfDownloadAclEntry,
       "caqIfDownloadAclFeature": caqIfDownloadAclFeature,
       "caqIfDownloadAclAddressType": caqIfDownloadAclAddressType,
       "caqIfDownloadAclHostAddress": caqIfDownloadAclHostAddress,
       "caqIfIpPhoneMapTable": caqIfIpPhoneMapTable,
       "caqIfIpPhoneMapEntry": caqIfIpPhoneMapEntry,
       "caqIfIpPhoneAddressType": caqIfIpPhoneAddressType,
       "caqIfIpPhoneHostAddress": caqIfIpPhoneHostAddress,
       "caqMIBNotifications": caqMIBNotifications,
       "caqMIBConformance": caqMIBConformance,
       "caqMIBCompliances": caqMIBCompliances,
       "caqMIBCompliance": caqMIBCompliance,
       "caqMIBCompliance2": caqMIBCompliance2,
       "caqMIBCompliance3": caqMIBCompliance3,
       "caqMIBCompliance4": caqMIBCompliance4,
       "caqMIBGroups": caqMIBGroups,
       "caqIfConfigGroup": caqIfConfigGroup,
       "caqIfAclConfigGroup": caqIfAclConfigGroup,
       "caqAclCpbGroup": caqAclCpbGroup,
       "caqIpAceGroup": caqIpAceGroup,
       "caqIpxAceGroup": caqIpxAceGroup,
       "caqMacAceGroup": caqMacAceGroup,
       "caqActionGroup": caqActionGroup,
       "caqPolicingGroup": caqPolicingGroup,
       "caqQosExcessRateGroup": caqQosExcessRateGroup,
       "caqQosMappingGroup": caqQosMappingGroup,
       "caqQueueAssignmentGroup": caqQueueAssignmentGroup,
       "caqQueueGroup": caqQueueGroup,
       "caqQosBridgedFlowPolicerGroup": caqQosBridgedFlowPolicerGroup,
       "caqQosMacVlanGroup": caqQosMacVlanGroup,
       "caqQosStatsGroup": caqQosStatsGroup,
       "caqSecurityGroup": caqSecurityGroup,
       "caqFlowPolicingCpbGroup": caqFlowPolicingCpbGroup,
       "caqQosStatsGroup2": caqQosStatsGroup2,
       "caqSecurityPBFGroup": caqSecurityPBFGroup,
       "caqQosExcessBurstGroup": caqQosExcessBurstGroup,
       "caqIfTrustDeviceGroup": caqIfTrustDeviceGroup,
       "caqLoggingGroup": caqLoggingGroup,
       "caqArpInspGroup": caqArpInspGroup,
       "caqSecurityRateLimitGroup": caqSecurityRateLimitGroup,
       "caqDscpMutationGroup": caqDscpMutationGroup,
       "caqQosDefaultActionGroup": caqQosDefaultActionGroup,
       "caqIfAclConfigGroup2": caqIfAclConfigGroup2,
       "caqIpEspGroup": caqIpEspGroup,
       "caqDscpRewriteGroup": caqDscpRewriteGroup,
       "caqAggPolicerOctetStatsGroup": caqAggPolicerOctetStatsGroup,
       "caqSecurityGroup2": caqSecurityGroup2,
       "caqIfSecurityAclConfigGroup": caqIfSecurityAclConfigGroup,
       "caqIpAceExtGroup": caqIpAceExtGroup,
       "caqAclHitCountGroup": caqAclHitCountGroup,
       "caqMacAceExtGroup": caqMacAceExtGroup,
       "caqMacPktClassifyVlanGroup": caqMacPktClassifyVlanGroup,
       "caqAclFeatureGroup": caqAclFeatureGroup,
       "caqPortAclHitCountGroup": caqPortAclHitCountGroup,
       "caqVlanAclHitCountGroup": caqVlanAclHitCountGroup,
       "caqQosL3StatsRateGroup": caqQosL3StatsRateGroup,
       "caqQosL3StatsPeakGroup": caqQosL3StatsPeakGroup,
       "caqAggPolicerOctetsRateGroup": caqAggPolicerOctetsRateGroup,
       "caqAggPolicerPacketsRateGroup": caqAggPolicerPacketsRateGroup,
       "caqAggPolicerOctetsPeakGroup": caqAggPolicerOctetsPeakGroup,
       "caqAggPolicerPacketsPeakGroup": caqAggPolicerPacketsPeakGroup,
       "caqQosPortRateGroup": caqQosPortRateGroup,
       "caqQosPortPeakGroup": caqQosPortPeakGroup,
       "caqSecurityActionDnldAceGroup": caqSecurityActionDnldAceGroup,
       "caqSecurityDownloadAclInfoGroup": caqSecurityDownloadAclInfoGroup,
       "caqSecurityDownloadIpAceGroup": caqSecurityDownloadIpAceGroup,
       "caqIfDownloadAclMapGroup": caqIfDownloadAclMapGroup,
       "caqIfIpPhoneMapGroup": caqIfIpPhoneMapGroup,
       "caqIpAceTypeGroup": caqIpAceTypeGroup,
       "caqIpOperClassifierGroup": caqIpOperClassifierGroup,
       "caqDownloadClassifierGroup": caqDownloadClassifierGroup,
       "caqArpLoggingSourceGroup": caqArpLoggingSourceGroup}
)
