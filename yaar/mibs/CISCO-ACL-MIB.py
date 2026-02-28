# SNMP MIB module (CISCO-ACL-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ACL-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:05:14 2026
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

(CiscoIpProtocol,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoIpProtocol")

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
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

(DisplayString,
 PhysAddress,
 RowStatus,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

ciscoACLMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 808)
)
if mibBuilder.loadTexts:
    ciscoACLMIB.setRevisions(
        ("2013-03-27 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoACLMIB.setLastUpdated("201303270000Z")
if mibBuilder.loadTexts:
    ciscoACLMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoACLMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoACLMIB.setDescription("This MIB module defines objects that describe Cisco Access Control Lists (ACL). This MIB describes different objects that enable the network administrator to remotely configure ACLs, apply them to interfaces and monitor their usage statistics. A typical application of this MIB module will facilitate monitoring of ACL match (sometimes referred as hit) counts. However, by no means does the definition of this MIB module prevent other applications from using it. An ACL is an ordered list of statements that deny or permit packets based on matching fields contained within the packet header (layer 3 source and destination addresses, layer 4 protocol, layer 4 source and destination port numbers, etc.) In addition there is an implicit *Deny All* at the end of the ACL. ACLs are used to perform packet filtering to control which packets are allowed through the network. Such control can help limit network traffic, and restrict the access of applications and devices on the network. Each one of these statements is referred to as an Access List Control Entry (ACE). Here is an example of an ACL configuration. ipv4 access-list V4Example 10 permit tcp any any ! ipv6 access-list V6Example 10 permit tcp any any ! The mechanism for monitoring ACL usage is by configuring, in the desired ACEs a counter label. A counter label is a name that is given to a counter and is defined in any ACE. ACEs that share the same Counter label name will have their counters aggregated into the same label. Here is an example of how to use counter labels. ipv4 access-list V4CounterExample 10 permit tcp any any counter CountPermits 20 permit udp any any counter CountPermits The same applies to IPv6 ACLs. This MIB consists of following tables: * caAclCfgTable Defines the ACLs configured in the device. * caAclIPV4ACECfgTable Defines the ACEs that make up an IPV4 ACL. * caAclIPV6ACECfgTable Defines the ACEs that make up an IPV6 ACL. * caAclAccessGroupCfgTable Defines the Access Control Groups (ACG) applied to interfaces on the device. * caAclLabelIntfStatsTable Defines the statistics for a specific ACE with counter labels attached to interfaces on the device. ")


# Types definitions


# TEXTUAL-CONVENTIONS



class CaAclTrafficDirection(TextualConvention, Integer32):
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
        description = "Enumeration value indicating the direction of the ACL ingress - in the ingress (input) direction, egress - in the egress (output) direction."


class CaAclACLIndex(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "A unique value, greater than zero, for each ACL name in the managed system. It is recommended that these values be assigned contiguously starting from 1. The value for each ACL name must remains constant at least from one re-initialization of the entity's network management system to the next re-initialization."


class CaAclSequenceNumber(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "A unsigned 32-bit integer value."


class CaAclPortOperator(TextualConvention, Integer32):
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
        *(("lt", 1),
          ("gt", 2),
          ("eq", 3),
          ("neq", 4),
          ("range", 5))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention represents the operator that will be applied on the transport layer source/destination ports. The port in packets to be filtered and the port (or port range in case of range(5)). lt(1) - match ports that are small than the configured value. gt(2) - match ports that are greater than the configured value. eq(3) - match ports that are equal to the configured value. neq(4) - match ports that are not equal to the configured value. range(5) - match ports in the range of configured values, inclusive."


class CaAclAction(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("permit", 1),
          ("deny", 2))
    )

    if mibBuilder.loadTexts:
        description = "Enumeration value indicating the action to be taken on packets that match the ACE. permit(1) the packet will be considered for further processing. deny(2) the packet will be dropped without any further processing."


class CaAclLogOption(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("log", 1),
          ("logInput", 2))
    )

    if mibBuilder.loadTexts:
        description = "Enumeration value indicating the log option that is to be applied to an ACE. Currently the options are log-input and log. The difference between log and logInput is that logInput logs all the information as in log, with the addition of ingress interface as well as the MAC address of the device that last handled the packet."


class CaAclTcpFlagsMatch(TextualConvention, Integer32):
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
        *(("matchAny", 1),
          ("matchAll", 2),
          ("matchNone", 3))
    )

    if mibBuilder.loadTexts:
        description = "An enumeration value indicating the type of matching that is to be done on the TCP flags field of the packet, providing that the packet being filtered is a TCP packet. matchAny(1) - take caAclAction if any of TCP flags in the packet match the configured value. matchAll(2) - take caAclAction only if all the TCP flags in packet match the configured value. matchNone(3) - take caAclAction only if none of the TCP flags in the packet match the configure value. "


class CaAclPrecedenceValue(TextualConvention, Integer32):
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
        *(("routine", 0),
          ("priority", 1),
          ("immediate", 2),
          ("flash", 3),
          ("flashOverride", 4),
          ("critical", 5),
          ("internet", 6),
          ("network", 7))
    )

    if mibBuilder.loadTexts:
        description = "An enumeration value indicating the value of the precedence field. It is specified as a number between 0 and 7, as defined in RFC-791."


# MIB Managed Objects in the order of their OIDs

_CaAclMIBObjects_ObjectIdentity = ObjectIdentity
caAclMIBObjects = _CaAclMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1)
)
_CaAclConfiguration_ObjectIdentity = ObjectIdentity
caAclConfiguration = _CaAclConfiguration_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1)
)
_CaAclCfgTable_Object = MibTable
caAclCfgTable = _CaAclCfgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 1)
)
if mibBuilder.loadTexts:
    caAclCfgTable.setStatus("current")
if mibBuilder.loadTexts:
    caAclCfgTable.setDescription("A table of ACL definitions. Each entry in this table defines a unique IPV4 or IPV6 ACL.")
_CaAclCfgTableEntry_Object = MibTableRow
caAclCfgTableEntry = _CaAclCfgTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 1, 1)
)
caAclCfgTableEntry.setIndexNames(
    (0, "CISCO-ACL-MIB", "caAclIndex"),
    (0, "CISCO-ACL-MIB", "caAclAddressType"),
)
if mibBuilder.loadTexts:
    caAclCfgTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    caAclCfgTableEntry.setDescription("A conceptual row in the caAclTable. Each entry of this table consists of acl index and the address type. This is so that the table may contain both IPV4 and IPV6 ACLs.")
_CaAclIndex_Type = CaAclACLIndex
_CaAclIndex_Object = MibTableColumn
caAclIndex = _CaAclIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 1, 1, 1),
    _CaAclIndex_Type()
)
caAclIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caAclIndex.setStatus("current")
if mibBuilder.loadTexts:
    caAclIndex.setDescription("An arbitrary (system assigned) index for each ACL name. The index is unique for each ACL name in the device, but is further qualified by the address family. For example, consider the following configuration: ipv4 access-list ACL1 10 permit ipv4 any any ! ipv6 access-list ACL1 10 permit ipv6 any any In this case the caAclIndex value for both ACLs will be the same.")
_CaAclAddressType_Type = InetAddressType
_CaAclAddressType_Object = MibTableColumn
caAclAddressType = _CaAclAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 1, 1, 2),
    _CaAclAddressType_Type()
)
caAclAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caAclAddressType.setStatus("current")
if mibBuilder.loadTexts:
    caAclAddressType.setDescription("This object defines the address family of the ACL.")


class _CaAclName_Type(SnmpAdminString):
    """Custom type caAclName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CaAclName_Type.__name__ = "SnmpAdminString"
_CaAclName_Object = MibTableColumn
caAclName = _CaAclName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 1, 1, 3),
    _CaAclName_Type()
)
caAclName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclName.setStatus("current")
if mibBuilder.loadTexts:
    caAclName.setDescription("A string that identifies the ACL name.")
_CaAclRowStatus_Type = RowStatus
_CaAclRowStatus_Object = MibTableColumn
caAclRowStatus = _CaAclRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 1, 1, 4),
    _CaAclRowStatus_Type()
)
caAclRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    caAclRowStatus.setDescription("This object is used to create, modify, or delete an entry in the caAclTable. A row can be created using the 'CreateAndGo' option. When the row is successfully created, the RowStatus will be set to active by the agent. Once a row becomes active, values in any other column within the row cannot be modified. A row may be deleted by setting the RowStatus for 'destroy'.")
_CaAclIPV4ACECfgTable_Object = MibTable
caAclIPV4ACECfgTable = _CaAclIPV4ACECfgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 2)
)
if mibBuilder.loadTexts:
    caAclIPV4ACECfgTable.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV4ACECfgTable.setDescription("A table of IPV4 ACE definitions. The ACE definition controls whether packets are accepted or rejected. The access control may be applied before sending the packet to the forwarding engine, or may be applied after the packet is processed by the forwarding engine. If two ACE entries with the same sequence number are configured the latter will overwrite the former.")
_CaAclIPV4ACECfgTableEntry_Object = MibTableRow
caAclIPV4ACECfgTableEntry = _CaAclIPV4ACECfgTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 2, 1)
)
caAclIPV4ACECfgTableEntry.setIndexNames(
    (0, "CISCO-ACL-MIB", "caAclIndex"),
    (0, "CISCO-ACL-MIB", "caAclAddressType"),
    (0, "CISCO-ACL-MIB", "caAclIPV4ACESequenceNumber"),
)
if mibBuilder.loadTexts:
    caAclIPV4ACECfgTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV4ACECfgTableEntry.setDescription("A conceptual row in the caAclIPV4ACLTable. Each entry of this table consists of a set of match criteria for a given ACL.")
_CaAclIPV4ACESequenceNumber_Type = CaAclSequenceNumber
_CaAclIPV4ACESequenceNumber_Object = MibTableColumn
caAclIPV4ACESequenceNumber = _CaAclIPV4ACESequenceNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 2, 1, 1),
    _CaAclIPV4ACESequenceNumber_Type()
)
caAclIPV4ACESequenceNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caAclIPV4ACESequenceNumber.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV4ACESequenceNumber.setDescription("This object uniquely identifies an ACE within an ACL. Sequence numbers are assigned to each permit/deny statement, causing the system to insert the statement in that numbered position within the ACL. If two ACE entries with the same sequence number are configured, the latter one will overwrite the former.")
_CaAclIPV4ACEAction_Type = CaAclAction
_CaAclIPV4ACEAction_Object = MibTableColumn
caAclIPV4ACEAction = _CaAclIPV4ACEAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 2, 1, 2),
    _CaAclIPV4ACEAction_Type()
)
caAclIPV4ACEAction.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV4ACEAction.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV4ACEAction.setDescription("This object indicates the type of action to be taken if the packet matches the given criteria. If it is set to permit(1), all packets matching this ACE will be allowed for further processing. If it is set to deny(2), all packets matching this ACE will be discarded.")
_CaAclIPV4ACEProtocol_Type = CiscoIpProtocol
_CaAclIPV4ACEProtocol_Object = MibTableColumn
caAclIPV4ACEProtocol = _CaAclIPV4ACEProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 2, 1, 3),
    _CaAclIPV4ACEProtocol_Type()
)
caAclIPV4ACEProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV4ACEProtocol.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV4ACEProtocol.setReference("RFC-790, Assigned Numbers, September 1981, Section Assigned Internet Protocol Numbers.")
if mibBuilder.loadTexts:
    caAclIPV4ACEProtocol.setDescription("This object identifies the layer 3 protocol type to be filtered by the ACE. Protocol numbers are defined in the Network Working Group Request For Comment documents.")
_CaAclIPV4ACESourceAddress_Type = InetAddress
_CaAclIPV4ACESourceAddress_Object = MibTableColumn
caAclIPV4ACESourceAddress = _CaAclIPV4ACESourceAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 2, 1, 4),
    _CaAclIPV4ACESourceAddress_Type()
)
caAclIPV4ACESourceAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV4ACESourceAddress.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV4ACESourceAddress.setDescription("This object determines the address of the network or host from which the packet is being sent. If this object value is 0.0.0.0 and the value of caAclIPV4ACESourceWildCardMask object in the same entry is 255.255.255.255, this entry matches any source address. If this object value is not 0.0.0.0 and the value of caAclIPV4ACESourceWildCardMask is 0.0.0.0, this entry matches specific host address defined in this object.")
_CaAclIPV4ACESourceWildCardMask_Type = InetAddress
_CaAclIPV4ACESourceWildCardMask_Object = MibTableColumn
caAclIPV4ACESourceWildCardMask = _CaAclIPV4ACESourceWildCardMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 2, 1, 5),
    _CaAclIPV4ACESourceWildCardMask_Type()
)
caAclIPV4ACESourceWildCardMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV4ACESourceWildCardMask.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV4ACESourceWildCardMask.setDescription("This object determines the mask of wild card address bits for caAclIPV4ACESourceAddress. Wild card masking is to indicate to the system whether to check or ignore the corresponding IP address bits when comparing the address bits in an ACL to a packet being submitted to the ACL. The default wild card mask is 0.0.0.0. The wild card mask is the inverse of a regular subnet mask. If the mask value 0.0.0.255 is applied to 1.2.3.0.")


class _CaAclIPV4ACESourceNetworkGroup_Type(SnmpAdminString):
    """Custom type caAclIPV4ACESourceNetworkGroup based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CaAclIPV4ACESourceNetworkGroup_Type.__name__ = "SnmpAdminString"
_CaAclIPV4ACESourceNetworkGroup_Object = MibTableColumn
caAclIPV4ACESourceNetworkGroup = _CaAclIPV4ACESourceNetworkGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 2, 1, 6),
    _CaAclIPV4ACESourceNetworkGroup_Type()
)
caAclIPV4ACESourceNetworkGroup.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV4ACESourceNetworkGroup.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV4ACESourceNetworkGroup.setDescription("This object defines the Source Network Object Group from which the packet is being sent.")
_CaAclIPV4ACESourcePortOperator_Type = CaAclPortOperator
_CaAclIPV4ACESourcePortOperator_Object = MibTableColumn
caAclIPV4ACESourcePortOperator = _CaAclIPV4ACESourcePortOperator_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 2, 1, 7),
    _CaAclIPV4ACESourcePortOperator_Type()
)
caAclIPV4ACESourcePortOperator.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV4ACESourcePortOperator.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV4ACESourcePortOperator.setDescription("This object defines the operation to be performed to the layer source port field. Source port fields are present only for IGMP, ICMP, SCTP, TCP, and UDP protocols. If caAclIPV4ACEProtocol is none of the ones listed above, this field should set to noOperator(1), which means not comparison is to be performed. If this field is set to range(5) then two port numbers are necessary. I.e., Both caAclIPV4ACESourcePort and caAclIPV4ACESourcePortUpper need to be provided.")
_CaAclIPV4ACESourcePort_Type = InetPortNumber
_CaAclIPV4ACESourcePort_Object = MibTableColumn
caAclIPV4ACESourcePort = _CaAclIPV4ACESourcePort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 2, 1, 8),
    _CaAclIPV4ACESourcePort_Type()
)
caAclIPV4ACESourcePort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV4ACESourcePort.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV4ACESourcePort.setDescription("This object defines the source port number of the layer 4 protocol. This is the field to be matched with the specified source port based on the caAclIPV4ACESourcePortOperator. If caAclIPV4ACESourcePortOperator is range(5) then this object will have the inclusive lower bound of the source port range that is to be matched.")
_CaAclIPV4ACESourcePortUpper_Type = InetPortNumber
_CaAclIPV4ACESourcePortUpper_Object = MibTableColumn
caAclIPV4ACESourcePortUpper = _CaAclIPV4ACESourcePortUpper_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 2, 1, 9),
    _CaAclIPV4ACESourcePortUpper_Type()
)
caAclIPV4ACESourcePortUpper.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV4ACESourcePortUpper.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV4ACESourcePortUpper.setDescription("This object defines the inclusive upper bound of the layer 4 source port range that is to be matched.")


class _CaAclIPV4ACESourcePortGroup_Type(SnmpAdminString):
    """Custom type caAclIPV4ACESourcePortGroup based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CaAclIPV4ACESourcePortGroup_Type.__name__ = "SnmpAdminString"
_CaAclIPV4ACESourcePortGroup_Object = MibTableColumn
caAclIPV4ACESourcePortGroup = _CaAclIPV4ACESourcePortGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 2, 1, 10),
    _CaAclIPV4ACESourcePortGroup_Type()
)
caAclIPV4ACESourcePortGroup.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV4ACESourcePortGroup.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV4ACESourcePortGroup.setDescription("This object defines the Source Port Object Group from which the packet is being sent.")
_CaAclIPV4ACEDestinationAddress_Type = InetAddress
_CaAclIPV4ACEDestinationAddress_Object = MibTableColumn
caAclIPV4ACEDestinationAddress = _CaAclIPV4ACEDestinationAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 2, 1, 11),
    _CaAclIPV4ACEDestinationAddress_Type()
)
caAclIPV4ACEDestinationAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV4ACEDestinationAddress.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV4ACEDestinationAddress.setDescription("This object determines the address of the network or host to which the packet is being sent. If this object value is 0.0.0.0 and the value of caAclIPV4ACLDestinationWildCardMask object in the same entry is 255.255.255.255, this entry matches any source IP address. If this object value is not 0.0.0.0 and the value of caAclIPV4ACLDestinationWildCardMask is 0.0.0.0, this entry matches the specific host address defined in this object.")
_CaAclIPV4ACEDestinationWildCardMask_Type = InetAddress
_CaAclIPV4ACEDestinationWildCardMask_Object = MibTableColumn
caAclIPV4ACEDestinationWildCardMask = _CaAclIPV4ACEDestinationWildCardMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 2, 1, 12),
    _CaAclIPV4ACEDestinationWildCardMask_Type()
)
caAclIPV4ACEDestinationWildCardMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV4ACEDestinationWildCardMask.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV4ACEDestinationWildCardMask.setDescription("This object determines the mask of wild card address bits for caAclIPV4ACLDestinationAddress. Wild card masking is to indicate to the system whether to check or ignore the corresponding IP address bits when comparing the address bits in an ACE to a packet being submitted to the ACE. The default wild card mask is 0.0.0.0. The wild card mask is the inverse of a regular subnet mask. If the mask value 0.0.0.255 is applied to the address 1.2.3.4, it will match all traffic from subnet 1.2.3.0.")


class _CaAclIPV4ACEDestinationNetworkGroup_Type(SnmpAdminString):
    """Custom type caAclIPV4ACEDestinationNetworkGroup based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CaAclIPV4ACEDestinationNetworkGroup_Type.__name__ = "SnmpAdminString"
_CaAclIPV4ACEDestinationNetworkGroup_Object = MibTableColumn
caAclIPV4ACEDestinationNetworkGroup = _CaAclIPV4ACEDestinationNetworkGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 2, 1, 13),
    _CaAclIPV4ACEDestinationNetworkGroup_Type()
)
caAclIPV4ACEDestinationNetworkGroup.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV4ACEDestinationNetworkGroup.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV4ACEDestinationNetworkGroup.setDescription("This object defines the Destination Network Object Group to which the packet is being sent.")
_CaAclIPV4ACEDestinationPortOperator_Type = CaAclPortOperator
_CaAclIPV4ACEDestinationPortOperator_Object = MibTableColumn
caAclIPV4ACEDestinationPortOperator = _CaAclIPV4ACEDestinationPortOperator_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 2, 1, 14),
    _CaAclIPV4ACEDestinationPortOperator_Type()
)
caAclIPV4ACEDestinationPortOperator.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV4ACEDestinationPortOperator.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV4ACEDestinationPortOperator.setDescription("This object defines the operation to be performed to the layer destination port field. Source port fields are present only for IGMP, ICMP, SCTP, TCP, and UDP protocols. If caAclIPV4ACLProtocol is none of the ones listed above, this field should set to noOperator(1), which means not comparison is to be performed. If this field is set to range(5) then two port numbers are necessary. I.e., Both caAclIPV4ACEDestinationPort and caAclIPV4ACEDestinationPortUpper need to be provided.")
_CaAclIPV4ACEDestinationPort_Type = InetPortNumber
_CaAclIPV4ACEDestinationPort_Object = MibTableColumn
caAclIPV4ACEDestinationPort = _CaAclIPV4ACEDestinationPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 2, 1, 15),
    _CaAclIPV4ACEDestinationPort_Type()
)
caAclIPV4ACEDestinationPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV4ACEDestinationPort.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV4ACEDestinationPort.setDescription("This object defines the destination port number of the layer 4 protocol. This is the field to be matched with the specified destination port based on the caAclIPV4ACLSourceOperator. If caAclIPV4ACLDestinationOperator is range(5) then this object will have the inclusive lower bound of the destination port range that is to be matched.")
_CaAclIPV4ACEDestinationPortUpper_Type = InetPortNumber
_CaAclIPV4ACEDestinationPortUpper_Object = MibTableColumn
caAclIPV4ACEDestinationPortUpper = _CaAclIPV4ACEDestinationPortUpper_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 2, 1, 16),
    _CaAclIPV4ACEDestinationPortUpper_Type()
)
caAclIPV4ACEDestinationPortUpper.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV4ACEDestinationPortUpper.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV4ACEDestinationPortUpper.setDescription("This object defines the inclusive upper bound of the layer 4 destination port range that is to be matched.")


class _CaAclIPV4ACEDestinationPortGroup_Type(SnmpAdminString):
    """Custom type caAclIPV4ACEDestinationPortGroup based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CaAclIPV4ACEDestinationPortGroup_Type.__name__ = "SnmpAdminString"
_CaAclIPV4ACEDestinationPortGroup_Object = MibTableColumn
caAclIPV4ACEDestinationPortGroup = _CaAclIPV4ACEDestinationPortGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 2, 1, 17),
    _CaAclIPV4ACEDestinationPortGroup_Type()
)
caAclIPV4ACEDestinationPortGroup.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV4ACEDestinationPortGroup.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV4ACEDestinationPortGroup.setDescription("This object defines the Source Port Object Group to which the packet is being sent.")


class _CaAclIPV4ACEDscpValue_Type(Unsigned32):
    """Custom type caAclIPV4ACEDscpValue based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 63),
    )


_CaAclIPV4ACEDscpValue_Type.__name__ = "Unsigned32"
_CaAclIPV4ACEDscpValue_Object = MibTableColumn
caAclIPV4ACEDscpValue = _CaAclIPV4ACEDscpValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 2, 1, 18),
    _CaAclIPV4ACEDscpValue_Type()
)
caAclIPV4ACEDscpValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV4ACEDscpValue.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV4ACEDscpValue.setDescription("This object defines the dscp value that will be considered in the match criteria against the value in the packet.")


class _CaAclIPV4ACETcpFlagsValue_Type(Unsigned32):
    """Custom type caAclIPV4ACETcpFlagsValue based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CaAclIPV4ACETcpFlagsValue_Type.__name__ = "Unsigned32"
_CaAclIPV4ACETcpFlagsValue_Object = MibTableColumn
caAclIPV4ACETcpFlagsValue = _CaAclIPV4ACETcpFlagsValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 2, 1, 19),
    _CaAclIPV4ACETcpFlagsValue_Type()
)
caAclIPV4ACETcpFlagsValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV4ACETcpFlagsValue.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV4ACETcpFlagsValue.setDescription("This object defines the value of the TCP flags which will be considered in the match criteria based on caAclIPV4ACLTcpFlagsMatchType. Users can select any desired combination of the TCP flags on which to filter TCP packets.")


class _CaAclIPV4ACETcpFlagsMask_Type(Unsigned32):
    """Custom type caAclIPV4ACETcpFlagsMask based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CaAclIPV4ACETcpFlagsMask_Type.__name__ = "Unsigned32"
_CaAclIPV4ACETcpFlagsMask_Object = MibTableColumn
caAclIPV4ACETcpFlagsMask = _CaAclIPV4ACETcpFlagsMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 2, 1, 20),
    _CaAclIPV4ACETcpFlagsMask_Type()
)
caAclIPV4ACETcpFlagsMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV4ACETcpFlagsMask.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV4ACETcpFlagsMask.setDescription("This object defines the mask value of the TCP flags field.")
_CaAclIPV4ACETcpFlagsMatchType_Type = CaAclTcpFlagsMatch
_CaAclIPV4ACETcpFlagsMatchType_Object = MibTableColumn
caAclIPV4ACETcpFlagsMatchType = _CaAclIPV4ACETcpFlagsMatchType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 2, 1, 21),
    _CaAclIPV4ACETcpFlagsMatchType_Type()
)
caAclIPV4ACETcpFlagsMatchType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV4ACETcpFlagsMatchType.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV4ACETcpFlagsMatchType.setDescription("This object defines the type of matching to be done on the TCP flags field.")


class _CaAclIPV4ACETosValue_Type(Unsigned32):
    """Custom type caAclIPV4ACETosValue based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16),
    )


_CaAclIPV4ACETosValue_Type.__name__ = "Unsigned32"
_CaAclIPV4ACETosValue_Object = MibTableColumn
caAclIPV4ACETosValue = _CaAclIPV4ACETosValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 2, 1, 22),
    _CaAclIPV4ACETosValue_Type()
)
caAclIPV4ACETosValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV4ACETosValue.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV4ACETosValue.setDescription("This object defines the value of the TOS field to be filtered. Packets can be filtered by the TOS level as specified by a number from 0 to 15. Use the value 16 to indicate that the TOS field should be ignored during matching.")
_CaAclIPV4ACEPrecedenceValue_Type = CaAclPrecedenceValue
_CaAclIPV4ACEPrecedenceValue_Object = MibTableColumn
caAclIPV4ACEPrecedenceValue = _CaAclIPV4ACEPrecedenceValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 2, 1, 23),
    _CaAclIPV4ACEPrecedenceValue_Type()
)
caAclIPV4ACEPrecedenceValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV4ACEPrecedenceValue.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV4ACEPrecedenceValue.setReference("RFC-791, Internet Protocol Darpa Internet Program Protocol Specification, September 1981.")
if mibBuilder.loadTexts:
    caAclIPV4ACEPrecedenceValue.setDescription("This object indicates the value of the precedence field to be filtered.")
_CaAclIPV4ACELogOption_Type = CaAclLogOption
_CaAclIPV4ACELogOption_Object = MibTableColumn
caAclIPV4ACELogOption = _CaAclIPV4ACELogOption_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 2, 1, 24),
    _CaAclIPV4ACELogOption_Type()
)
caAclIPV4ACELogOption.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV4ACELogOption.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV4ACELogOption.setDescription("This object defines the value of the log option field to be applied to packets that match this ACE entry.")


class _CaAclIPV4ACECounterLabel_Type(SnmpAdminString):
    """Custom type caAclIPV4ACECounterLabel based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CaAclIPV4ACECounterLabel_Type.__name__ = "SnmpAdminString"
_CaAclIPV4ACECounterLabel_Object = MibTableColumn
caAclIPV4ACECounterLabel = _CaAclIPV4ACECounterLabel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 2, 1, 25),
    _CaAclIPV4ACECounterLabel_Type()
)
caAclIPV4ACECounterLabel.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV4ACECounterLabel.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV4ACECounterLabel.setDescription("This object defines the counter label name for this ACE. ACEs that share the same counter label name will have their hit counts aggregated into the same counter label name.")


class _CaAclIPV4ACERemark_Type(SnmpAdminString):
    """Custom type caAclIPV4ACERemark based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 100),
    )


_CaAclIPV4ACERemark_Type.__name__ = "SnmpAdminString"
_CaAclIPV4ACERemark_Object = MibTableColumn
caAclIPV4ACERemark = _CaAclIPV4ACERemark_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 2, 1, 26),
    _CaAclIPV4ACERemark_Type()
)
caAclIPV4ACERemark.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV4ACERemark.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV4ACERemark.setDescription("This object defines a comment in the ACL. It helps the user to define some meaningful comment to identify the ACE quickly, or to know the purpose of a set of ACEs. This field is not used during packet matching.")
_CaAclIPV4ACERowStatus_Type = RowStatus
_CaAclIPV4ACERowStatus_Object = MibTableColumn
caAclIPV4ACERowStatus = _CaAclIPV4ACERowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 2, 1, 27),
    _CaAclIPV4ACERowStatus_Type()
)
caAclIPV4ACERowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV4ACERowStatus.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV4ACERowStatus.setDescription("This object is used to create, modify, or delete an entry in the caAclIPV4ACLTable. A row can be created using the 'CreateAndGo' option. When the row is successfully created, the RowStatus will be set to active by the agent. A row may be deleted by setting the RowStatus for 'destroy'. The minimum objects required to delete a row in this table is simply the sequence number (caAclIPV4ACESequenceNumber).")
_CaAclIPV6ACECfgTable_Object = MibTable
caAclIPV6ACECfgTable = _CaAclIPV6ACECfgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 3)
)
if mibBuilder.loadTexts:
    caAclIPV6ACECfgTable.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV6ACECfgTable.setDescription("A table of IPV6 ACE definitions. The ACE definition controls whether packets are accepted or rejected. The access control may be applied before sending the packet to the forwarding engine, or may be applied after the packet is processed by the forwarding engine.")
_CaAclIPV6ACECfgTableEntry_Object = MibTableRow
caAclIPV6ACECfgTableEntry = _CaAclIPV6ACECfgTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 3, 1)
)
caAclIPV6ACECfgTableEntry.setIndexNames(
    (0, "CISCO-ACL-MIB", "caAclIndex"),
    (0, "CISCO-ACL-MIB", "caAclAddressType"),
    (0, "CISCO-ACL-MIB", "caAclIPV6ACESequenceNumber"),
)
if mibBuilder.loadTexts:
    caAclIPV6ACECfgTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV6ACECfgTableEntry.setDescription("A conceptual row in the caAclIPV6ACLTable. Each entry of this table consists of a set of match criteria for a given ACL.")
_CaAclIPV6ACESequenceNumber_Type = CaAclSequenceNumber
_CaAclIPV6ACESequenceNumber_Object = MibTableColumn
caAclIPV6ACESequenceNumber = _CaAclIPV6ACESequenceNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 3, 1, 1),
    _CaAclIPV6ACESequenceNumber_Type()
)
caAclIPV6ACESequenceNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caAclIPV6ACESequenceNumber.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV6ACESequenceNumber.setDescription("This object uniquely identifies an ACE within an ACL. Sequence numbers are assigned to each permit/deny statement, causing the system to insert the statement in that numbered position within the ACL.")
_CaAclIPV6ACEAction_Type = CaAclAction
_CaAclIPV6ACEAction_Object = MibTableColumn
caAclIPV6ACEAction = _CaAclIPV6ACEAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 3, 1, 2),
    _CaAclIPV6ACEAction_Type()
)
caAclIPV6ACEAction.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV6ACEAction.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV6ACEAction.setDescription("This object indicates the type of action to be taken if the packet matches the given criteria. If it is set to permit(1), all packets matching this ACE will be allowed for further processing. If it is set to deny(2), all packets matching this ACE will be discarded.")
_CaAclIPV6ACEProtocol_Type = CiscoIpProtocol
_CaAclIPV6ACEProtocol_Object = MibTableColumn
caAclIPV6ACEProtocol = _CaAclIPV6ACEProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 3, 1, 3),
    _CaAclIPV6ACEProtocol_Type()
)
caAclIPV6ACEProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV6ACEProtocol.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV6ACEProtocol.setReference("RFC-790, Assigned Numbers, September 1981, Section Assigned Internet Protocol Numbers.")
if mibBuilder.loadTexts:
    caAclIPV6ACEProtocol.setDescription("This object identifies the protocol type to be filtered by the ACE. Protocol numbers are defined in the Network Working Group Request For Comment (RFC) documents.")
_CaAclIPV6ACESourceAddress_Type = InetAddress
_CaAclIPV6ACESourceAddress_Object = MibTableColumn
caAclIPV6ACESourceAddress = _CaAclIPV6ACESourceAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 3, 1, 4),
    _CaAclIPV6ACESourceAddress_Type()
)
caAclIPV6ACESourceAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV6ACESourceAddress.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV6ACESourceAddress.setDescription("This object determines the address of the network or host from which the packet is being sent. If this object value is 0::0 and the value of caAclIPV6ACLSourcePrefixLength is 0 then this matches any source address. If this object value is not 0::0 and the value of caAclIPV6ACLSourcePrefixLength is less than 128, this entry matches the all the addresses that are in the sub-net. If this object value is 0::0 and the value of caAclIPV6ACLSourcePrefixLength is also 0, this entry matches all hosts.")


class _CaAclIPV6ACESourcePrefixLength_Type(Integer32):
    """Custom type caAclIPV6ACESourcePrefixLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 128),
    )


_CaAclIPV6ACESourcePrefixLength_Type.__name__ = "Integer32"
_CaAclIPV6ACESourcePrefixLength_Object = MibTableColumn
caAclIPV6ACESourcePrefixLength = _CaAclIPV6ACESourcePrefixLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 3, 1, 5),
    _CaAclIPV6ACESourcePrefixLength_Type()
)
caAclIPV6ACESourcePrefixLength.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV6ACESourcePrefixLength.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV6ACESourcePrefixLength.setDescription("This object determines the number of bits in the field caAclIPV6ACLSourceAddress to be checked. If the value of this object is 0, then the source address in the packet must match caAclIPV6ACESourceAddress exactly for the ACE action to be taken.")


class _CaAclIPV6ACESourceNetworkGroup_Type(SnmpAdminString):
    """Custom type caAclIPV6ACESourceNetworkGroup based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CaAclIPV6ACESourceNetworkGroup_Type.__name__ = "SnmpAdminString"
_CaAclIPV6ACESourceNetworkGroup_Object = MibTableColumn
caAclIPV6ACESourceNetworkGroup = _CaAclIPV6ACESourceNetworkGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 3, 1, 6),
    _CaAclIPV6ACESourceNetworkGroup_Type()
)
caAclIPV6ACESourceNetworkGroup.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV6ACESourceNetworkGroup.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV6ACESourceNetworkGroup.setDescription("This object defines the Source Network Object Group from which the packet is being sent.")
_CaAclIPV6ACESourcePortOperator_Type = CaAclPortOperator
_CaAclIPV6ACESourcePortOperator_Object = MibTableColumn
caAclIPV6ACESourcePortOperator = _CaAclIPV6ACESourcePortOperator_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 3, 1, 7),
    _CaAclIPV6ACESourcePortOperator_Type()
)
caAclIPV6ACESourcePortOperator.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV6ACESourcePortOperator.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV6ACESourcePortOperator.setDescription("This object defines the operation to be performed to the layer source port field. Source port fields are present only for IGMP, ICMP, SCTP, TCP, and UDP protocols. If caAclIPV6ACLProtocol is none of the ones listed above, this field should set to noOperator(1), which means not comparison is to be performed. If this field is set to range(5) then two port numbers are necessary. I.e., Both caAclIPV6ACLSourcePort and caAclIPV6ACLSourcePortUpper need to be provided.")
_CaAclIPV6ACESourcePort_Type = InetPortNumber
_CaAclIPV6ACESourcePort_Object = MibTableColumn
caAclIPV6ACESourcePort = _CaAclIPV6ACESourcePort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 3, 1, 8),
    _CaAclIPV6ACESourcePort_Type()
)
caAclIPV6ACESourcePort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV6ACESourcePort.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV6ACESourcePort.setDescription("This object defines the source port number of the layer 4 protocol. This is the field to be matched with the specified source port based on the caAclIPV6ACLSourceOperator. If caAclIPV6ACLSourceOperator is range(5) then this object wail have the inclusive lower bound of the source port range that is to be matched.")
_CaAclIPV6ACESourcePortUpper_Type = InetPortNumber
_CaAclIPV6ACESourcePortUpper_Object = MibTableColumn
caAclIPV6ACESourcePortUpper = _CaAclIPV6ACESourcePortUpper_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 3, 1, 9),
    _CaAclIPV6ACESourcePortUpper_Type()
)
caAclIPV6ACESourcePortUpper.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV6ACESourcePortUpper.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV6ACESourcePortUpper.setDescription("This object defines the inclusive upper bound of the layer 4 source port range that is to be matched.")


class _CaAclIPV6ACESourcePortGroup_Type(SnmpAdminString):
    """Custom type caAclIPV6ACESourcePortGroup based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CaAclIPV6ACESourcePortGroup_Type.__name__ = "SnmpAdminString"
_CaAclIPV6ACESourcePortGroup_Object = MibTableColumn
caAclIPV6ACESourcePortGroup = _CaAclIPV6ACESourcePortGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 3, 1, 10),
    _CaAclIPV6ACESourcePortGroup_Type()
)
caAclIPV6ACESourcePortGroup.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV6ACESourcePortGroup.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV6ACESourcePortGroup.setDescription("This object defines the Source Port Object Group from which the packet is being sent.")
_CaAclIPV6ACEDestinationAddress_Type = InetAddress
_CaAclIPV6ACEDestinationAddress_Object = MibTableColumn
caAclIPV6ACEDestinationAddress = _CaAclIPV6ACEDestinationAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 3, 1, 11),
    _CaAclIPV6ACEDestinationAddress_Type()
)
caAclIPV6ACEDestinationAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV6ACEDestinationAddress.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV6ACEDestinationAddress.setDescription("This object determines the address of the network or host to which the packet is being sent. If this object value is 0::0 and the value of caAclIPV6ACLSourcePrefixLength is 0 then this matches any source address. If this object value is not 0::0 and the value of caAclIPV6ACLSourcePrefixLength is less than 128, this entry matches the all the addresses that are in the sub-net. If this object value is 0::0 and the value of caAclIPV6ACLSourcePrefixLength is also 0, this entry matches all osts.")


class _CaAclIPV6ACEDestinationPrefixLength_Type(Integer32):
    """Custom type caAclIPV6ACEDestinationPrefixLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 128),
    )


_CaAclIPV6ACEDestinationPrefixLength_Type.__name__ = "Integer32"
_CaAclIPV6ACEDestinationPrefixLength_Object = MibTableColumn
caAclIPV6ACEDestinationPrefixLength = _CaAclIPV6ACEDestinationPrefixLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 3, 1, 12),
    _CaAclIPV6ACEDestinationPrefixLength_Type()
)
caAclIPV6ACEDestinationPrefixLength.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV6ACEDestinationPrefixLength.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV6ACEDestinationPrefixLength.setDescription("This object determines the number of bits in the field caAclIPV6ACLDestinationAddress to be checked. If the value of this object is 0, then the source address in the packet must match caAclIPV6ACEDestinationAddress exactly for the ACE action to be taken.")


class _CaAclIPV6ACEDestinationNetworkGroup_Type(SnmpAdminString):
    """Custom type caAclIPV6ACEDestinationNetworkGroup based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CaAclIPV6ACEDestinationNetworkGroup_Type.__name__ = "SnmpAdminString"
_CaAclIPV6ACEDestinationNetworkGroup_Object = MibTableColumn
caAclIPV6ACEDestinationNetworkGroup = _CaAclIPV6ACEDestinationNetworkGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 3, 1, 13),
    _CaAclIPV6ACEDestinationNetworkGroup_Type()
)
caAclIPV6ACEDestinationNetworkGroup.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV6ACEDestinationNetworkGroup.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV6ACEDestinationNetworkGroup.setDescription("This object defines the Source Network Object Group to which the packet is being sent.")
_CaAclIPV6ACEDestinationPortOperator_Type = CaAclPortOperator
_CaAclIPV6ACEDestinationPortOperator_Object = MibTableColumn
caAclIPV6ACEDestinationPortOperator = _CaAclIPV6ACEDestinationPortOperator_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 3, 1, 14),
    _CaAclIPV6ACEDestinationPortOperator_Type()
)
caAclIPV6ACEDestinationPortOperator.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV6ACEDestinationPortOperator.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV6ACEDestinationPortOperator.setDescription("This object defines the operation to be performed to the layer destination port field. Source port fields are present only for IGMP, ICMP, SCTP, TCP, and UDP protocols. If caAclIPV6ACLProtocol is none of the ones listed above, this field should set to noOperator(1), which means no comparison is to be performed. If this field is set to range(5) then two port numbers are necessary. I.e., Both caAclIPV6ACLDestinationPort and caAclIPV6ACLDestinationPortUpper need to be provided.")
_CaAclIPV6ACEDestinationPort_Type = InetPortNumber
_CaAclIPV6ACEDestinationPort_Object = MibTableColumn
caAclIPV6ACEDestinationPort = _CaAclIPV6ACEDestinationPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 3, 1, 15),
    _CaAclIPV6ACEDestinationPort_Type()
)
caAclIPV6ACEDestinationPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV6ACEDestinationPort.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV6ACEDestinationPort.setDescription("This object defines the destination port number of the layer 4 protocol. This is the field to be matched with the specified destination port based on the caAclIPV6ACLSourceOperator. If caAclIPV6ACLDestinationOperator is range(5) then this object will have the inclusive lower bound of the destination port range that is to be matched.")
_CaAclIPV6ACEDestinationPortUpper_Type = InetPortNumber
_CaAclIPV6ACEDestinationPortUpper_Object = MibTableColumn
caAclIPV6ACEDestinationPortUpper = _CaAclIPV6ACEDestinationPortUpper_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 3, 1, 16),
    _CaAclIPV6ACEDestinationPortUpper_Type()
)
caAclIPV6ACEDestinationPortUpper.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV6ACEDestinationPortUpper.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV6ACEDestinationPortUpper.setDescription("This object defines the inclusive upper bound of the layer 4 destination port range that is to be matched.")


class _CaAclIPV6ACEDestinationPortGroup_Type(SnmpAdminString):
    """Custom type caAclIPV6ACEDestinationPortGroup based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CaAclIPV6ACEDestinationPortGroup_Type.__name__ = "SnmpAdminString"
_CaAclIPV6ACEDestinationPortGroup_Object = MibTableColumn
caAclIPV6ACEDestinationPortGroup = _CaAclIPV6ACEDestinationPortGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 3, 1, 17),
    _CaAclIPV6ACEDestinationPortGroup_Type()
)
caAclIPV6ACEDestinationPortGroup.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV6ACEDestinationPortGroup.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV6ACEDestinationPortGroup.setDescription("This object defines the Source Port Object Group to which the packet is being sent.")


class _CaAclIPV6ACETrafficClassValue_Type(Unsigned32):
    """Custom type caAclIPV6ACETrafficClassValue based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CaAclIPV6ACETrafficClassValue_Type.__name__ = "Unsigned32"
_CaAclIPV6ACETrafficClassValue_Object = MibTableColumn
caAclIPV6ACETrafficClassValue = _CaAclIPV6ACETrafficClassValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 3, 1, 18),
    _CaAclIPV6ACETrafficClassValue_Type()
)
caAclIPV6ACETrafficClassValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV6ACETrafficClassValue.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV6ACETrafficClassValue.setDescription("This object defines the traffic class value that will be considered in the match criteria against the value in the packet.")


class _CaAclIPV6ACETcpFlagsValue_Type(Unsigned32):
    """Custom type caAclIPV6ACETcpFlagsValue based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CaAclIPV6ACETcpFlagsValue_Type.__name__ = "Unsigned32"
_CaAclIPV6ACETcpFlagsValue_Object = MibTableColumn
caAclIPV6ACETcpFlagsValue = _CaAclIPV6ACETcpFlagsValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 3, 1, 19),
    _CaAclIPV6ACETcpFlagsValue_Type()
)
caAclIPV6ACETcpFlagsValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV6ACETcpFlagsValue.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV6ACETcpFlagsValue.setReference("RFC-793, Transmission Control Protocol, Darpa Internet Program Protocol Specification, September 1981.")
if mibBuilder.loadTexts:
    caAclIPV6ACETcpFlagsValue.setDescription("This object defines the value of the TCP flags which will be considered in the match criteria based on caAclIPV6ACLTcpFlagsMatchType. Users can select any desired combination of the TCP flags on which to filter TCP packets.")


class _CaAclIPV6ACETcpFlagsMask_Type(Unsigned32):
    """Custom type caAclIPV6ACETcpFlagsMask based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CaAclIPV6ACETcpFlagsMask_Type.__name__ = "Unsigned32"
_CaAclIPV6ACETcpFlagsMask_Object = MibTableColumn
caAclIPV6ACETcpFlagsMask = _CaAclIPV6ACETcpFlagsMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 3, 1, 20),
    _CaAclIPV6ACETcpFlagsMask_Type()
)
caAclIPV6ACETcpFlagsMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV6ACETcpFlagsMask.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV6ACETcpFlagsMask.setDescription("This object defines the mask value of the TCP flags field.")
_CaAclIPV6ACETcpFlagsMatchType_Type = CaAclTcpFlagsMatch
_CaAclIPV6ACETcpFlagsMatchType_Object = MibTableColumn
caAclIPV6ACETcpFlagsMatchType = _CaAclIPV6ACETcpFlagsMatchType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 3, 1, 21),
    _CaAclIPV6ACETcpFlagsMatchType_Type()
)
caAclIPV6ACETcpFlagsMatchType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV6ACETcpFlagsMatchType.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV6ACETcpFlagsMatchType.setDescription("This object defines the type of matching to be done on the TCP flags field.")
_CaAclIPV6ACELogOption_Type = CaAclLogOption
_CaAclIPV6ACELogOption_Object = MibTableColumn
caAclIPV6ACELogOption = _CaAclIPV6ACELogOption_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 3, 1, 22),
    _CaAclIPV6ACELogOption_Type()
)
caAclIPV6ACELogOption.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV6ACELogOption.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV6ACELogOption.setDescription("This object defines the value of the log option field to be applied to packets that match this ACE entry.")


class _CaAclIPV6ACECounterLabel_Type(SnmpAdminString):
    """Custom type caAclIPV6ACECounterLabel based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CaAclIPV6ACECounterLabel_Type.__name__ = "SnmpAdminString"
_CaAclIPV6ACECounterLabel_Object = MibTableColumn
caAclIPV6ACECounterLabel = _CaAclIPV6ACECounterLabel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 3, 1, 23),
    _CaAclIPV6ACECounterLabel_Type()
)
caAclIPV6ACECounterLabel.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV6ACECounterLabel.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV6ACECounterLabel.setDescription("This object defines the counter label name for this ACE. ACEs that share the same counter label name will have their hit counts aggregated into the same counter label name.")


class _CaAclIPV6ACERemark_Type(SnmpAdminString):
    """Custom type caAclIPV6ACERemark based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 100),
    )


_CaAclIPV6ACERemark_Type.__name__ = "SnmpAdminString"
_CaAclIPV6ACERemark_Object = MibTableColumn
caAclIPV6ACERemark = _CaAclIPV6ACERemark_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 3, 1, 24),
    _CaAclIPV6ACERemark_Type()
)
caAclIPV6ACERemark.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV6ACERemark.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV6ACERemark.setDescription("This object defines a comment in the ACL. It helps the user to define some meaningful comment to identify the ACE quickly, or to know the purpose of a set of ACEs. This field is not used during packet matching.")
_CaAclIPV6ACERowStatus_Type = RowStatus
_CaAclIPV6ACERowStatus_Object = MibTableColumn
caAclIPV6ACERowStatus = _CaAclIPV6ACERowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 3, 1, 25),
    _CaAclIPV6ACERowStatus_Type()
)
caAclIPV6ACERowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclIPV6ACERowStatus.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV6ACERowStatus.setDescription("This object is used to create, modify, or delete an entry in the caAclIPV6ACLTable. A row can be created using the 'CreateAndGo' option. When the row is successfully created, the RowStatus will be set to active by the agent. A row may be deleted by setting the RowStatus for 'destroy'. The minimum objects required to delete a row in this table is simply the sequence number (caAclIPV6ACESequenceNumber).")
_CaAclAccessGroupCfgTable_Object = MibTable
caAclAccessGroupCfgTable = _CaAclAccessGroupCfgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 4)
)
if mibBuilder.loadTexts:
    caAclAccessGroupCfgTable.setStatus("current")
if mibBuilder.loadTexts:
    caAclAccessGroupCfgTable.setDescription("This table lists the ACLs configured on the device and applied on an interface in the ingress or egress direction.")
_CaAclAccessGroupCfgEntry_Object = MibTableRow
caAclAccessGroupCfgEntry = _CaAclAccessGroupCfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 4, 1)
)
caAclAccessGroupCfgEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-ACL-MIB", "caAclAccessGroupCfgAddressType"),
    (0, "CISCO-ACL-MIB", "caAclAccessGroupDirection"),
    (0, "CISCO-ACL-MIB", "caAclAccessGroupSequenceNumber"),
)
if mibBuilder.loadTexts:
    caAclAccessGroupCfgEntry.setStatus("current")
if mibBuilder.loadTexts:
    caAclAccessGroupCfgEntry.setDescription("This entry describes an ACL configured on the device and applied to an interface.")
_CaAclAccessGroupACL_Type = CaAclACLIndex
_CaAclAccessGroupACL_Object = MibTableColumn
caAclAccessGroupACL = _CaAclAccessGroupACL_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 4, 1, 1),
    _CaAclAccessGroupACL_Type()
)
caAclAccessGroupACL.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclAccessGroupACL.setStatus("current")
if mibBuilder.loadTexts:
    caAclAccessGroupACL.setDescription("The name of the ACL associated with this entry.")
_CaAclAccessGroupCfgAddressType_Type = InetAddressType
_CaAclAccessGroupCfgAddressType_Object = MibTableColumn
caAclAccessGroupCfgAddressType = _CaAclAccessGroupCfgAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 4, 1, 2),
    _CaAclAccessGroupCfgAddressType_Type()
)
caAclAccessGroupCfgAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caAclAccessGroupCfgAddressType.setStatus("current")
if mibBuilder.loadTexts:
    caAclAccessGroupCfgAddressType.setDescription("This entry describes the address family of the access group being applied on the interface.")
_CaAclAccessGroupDirection_Type = CaAclTrafficDirection
_CaAclAccessGroupDirection_Object = MibTableColumn
caAclAccessGroupDirection = _CaAclAccessGroupDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 4, 1, 3),
    _CaAclAccessGroupDirection_Type()
)
caAclAccessGroupDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caAclAccessGroupDirection.setStatus("current")
if mibBuilder.loadTexts:
    caAclAccessGroupDirection.setDescription("This object defines the direction in which the ACL is applied.")
_CaAclAccessGroupSequenceNumber_Type = CaAclSequenceNumber
_CaAclAccessGroupSequenceNumber_Object = MibTableColumn
caAclAccessGroupSequenceNumber = _CaAclAccessGroupSequenceNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 4, 1, 4),
    _CaAclAccessGroupSequenceNumber_Type()
)
caAclAccessGroupSequenceNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caAclAccessGroupSequenceNumber.setStatus("current")
if mibBuilder.loadTexts:
    caAclAccessGroupSequenceNumber.setDescription("This object uniquely identifies the order that Access Group applied to a interface. It can be used by platforms that support applying more than one Access List per address family per direction. For example: interface GigabitEthernet 0/0 ipv4 access-group ACL1 ACL2 ACL2 ingress ! ")
_CaAclAccessGroupRowStatus_Type = RowStatus
_CaAclAccessGroupRowStatus_Object = MibTableColumn
caAclAccessGroupRowStatus = _CaAclAccessGroupRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 1, 4, 1, 5),
    _CaAclAccessGroupRowStatus_Type()
)
caAclAccessGroupRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caAclAccessGroupRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    caAclAccessGroupRowStatus.setDescription("This object is used to create, modify, or delete an entry in the caAclAccessGroupCfgTable. A row can be created using the 'CreateAndGo' option. When the row is successfully created, the RowStatus will be set to active by the agent. Once a row becomes active, values in any other column within the row cannot be modified. A row may be deleted by setting the RowStatus for 'destroy'.")
_CaAclStats_ObjectIdentity = ObjectIdentity
caAclStats = _CaAclStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 2)
)
_CaAclLabelIntfStatsTable_Object = MibTable
caAclLabelIntfStatsTable = _CaAclLabelIntfStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 2, 1)
)
if mibBuilder.loadTexts:
    caAclLabelIntfStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    caAclLabelIntfStatsTable.setDescription("This table describes the statistics for all ACEs with assigned counter labels, attached to interfaces on the device. An entry in this table is created when an ACL containing an ACE that references the specified counter label name is applied to an interface. An entry in this table is deleted when an ACL containing an ACE that references the specified counter lable name is removed from an interface.")
_CaAclLabelIntfStatsEntry_Object = MibTableRow
caAclLabelIntfStatsEntry = _CaAclLabelIntfStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 2, 1, 1)
)
caAclLabelIntfStatsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-ACL-MIB", "caAclAccessGroupCfgAddressType"),
    (0, "CISCO-ACL-MIB", "caAclAccessGroupDirection"),
    (0, "CISCO-ACL-MIB", "caAclIntfStatsCounterLabelName"),
)
if mibBuilder.loadTexts:
    caAclLabelIntfStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    caAclLabelIntfStatsEntry.setDescription("Each entry in this table provides the aggregated counters for all ACEs applied on the given interface/direction that have been assigned the same counter label.")


class _CaAclIntfStatsCounterLabelName_Type(SnmpAdminString):
    """Custom type caAclIntfStatsCounterLabelName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CaAclIntfStatsCounterLabelName_Type.__name__ = "SnmpAdminString"
_CaAclIntfStatsCounterLabelName_Object = MibTableColumn
caAclIntfStatsCounterLabelName = _CaAclIntfStatsCounterLabelName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 2, 1, 1, 1),
    _CaAclIntfStatsCounterLabelName_Type()
)
caAclIntfStatsCounterLabelName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caAclIntfStatsCounterLabelName.setStatus("current")
if mibBuilder.loadTexts:
    caAclIntfStatsCounterLabelName.setDescription("The counter label index associated with this set of statistics.")
_CaAclIntfStatsPackets_Type = Counter64
_CaAclIntfStatsPackets_Object = MibTableColumn
caAclIntfStatsPackets = _CaAclIntfStatsPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 2, 1, 1, 2),
    _CaAclIntfStatsPackets_Type()
)
caAclIntfStatsPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caAclIntfStatsPackets.setStatus("current")
if mibBuilder.loadTexts:
    caAclIntfStatsPackets.setUnits("packets")
if mibBuilder.loadTexts:
    caAclIntfStatsPackets.setDescription("The total number of packets that match this counter label.")
_CaAclIntfStatsOctets_Type = Counter64
_CaAclIntfStatsOctets_Object = MibTableColumn
caAclIntfStatsOctets = _CaAclIntfStatsOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 1, 2, 1, 1, 3),
    _CaAclIntfStatsOctets_Type()
)
caAclIntfStatsOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caAclIntfStatsOctets.setStatus("current")
if mibBuilder.loadTexts:
    caAclIntfStatsOctets.setUnits("bytes")
if mibBuilder.loadTexts:
    caAclIntfStatsOctets.setDescription("The total number of octets that match this counter label.")
_CaAclMIBConformance_ObjectIdentity = ObjectIdentity
caAclMIBConformance = _CaAclMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 2)
)
_CaAclMIBACEConform_ObjectIdentity = ObjectIdentity
caAclMIBACEConform = _CaAclMIBACEConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 2, 1)
)
_CaAclMIBACECompliances_ObjectIdentity = ObjectIdentity
caAclMIBACECompliances = _CaAclMIBACECompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 2, 1, 1)
)
_CaAclMIBCfgGroups_ObjectIdentity = ObjectIdentity
caAclMIBCfgGroups = _CaAclMIBCfgGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 2, 1, 2)
)

# Managed Objects groups

caAclMIBCfgGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 2, 1, 2, 1)
)
caAclMIBCfgGroup.setObjects(
      *(("CISCO-ACL-MIB", "caAclName"),
        ("CISCO-ACL-MIB", "caAclRowStatus"))
)
if mibBuilder.loadTexts:
    caAclMIBCfgGroup.setStatus("current")
if mibBuilder.loadTexts:
    caAclMIBCfgGroup.setDescription("This group contains objects describing ACLs.")

caAclIPV4ACLMIBACEGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 2, 1, 2, 2)
)
caAclIPV4ACLMIBACEGroup.setObjects(
      *(("CISCO-ACL-MIB", "caAclIPV4ACEAction"),
        ("CISCO-ACL-MIB", "caAclIPV4ACEProtocol"),
        ("CISCO-ACL-MIB", "caAclIPV4ACESourceAddress"),
        ("CISCO-ACL-MIB", "caAclIPV4ACESourceWildCardMask"),
        ("CISCO-ACL-MIB", "caAclIPV4ACESourceNetworkGroup"),
        ("CISCO-ACL-MIB", "caAclIPV4ACESourcePortOperator"),
        ("CISCO-ACL-MIB", "caAclIPV4ACESourcePort"),
        ("CISCO-ACL-MIB", "caAclIPV4ACESourcePortUpper"),
        ("CISCO-ACL-MIB", "caAclIPV4ACESourcePortGroup"),
        ("CISCO-ACL-MIB", "caAclIPV4ACEDestinationAddress"),
        ("CISCO-ACL-MIB", "caAclIPV4ACEDestinationWildCardMask"),
        ("CISCO-ACL-MIB", "caAclIPV4ACEDestinationNetworkGroup"),
        ("CISCO-ACL-MIB", "caAclIPV4ACEDestinationPortOperator"),
        ("CISCO-ACL-MIB", "caAclIPV4ACEDestinationPort"),
        ("CISCO-ACL-MIB", "caAclIPV4ACEDestinationPortUpper"),
        ("CISCO-ACL-MIB", "caAclIPV4ACEDestinationPortGroup"),
        ("CISCO-ACL-MIB", "caAclIPV4ACEDscpValue"),
        ("CISCO-ACL-MIB", "caAclIPV4ACETcpFlagsValue"),
        ("CISCO-ACL-MIB", "caAclIPV4ACETcpFlagsMask"),
        ("CISCO-ACL-MIB", "caAclIPV4ACETcpFlagsMatchType"),
        ("CISCO-ACL-MIB", "caAclIPV4ACETosValue"),
        ("CISCO-ACL-MIB", "caAclIPV4ACEPrecedenceValue"),
        ("CISCO-ACL-MIB", "caAclIPV4ACELogOption"),
        ("CISCO-ACL-MIB", "caAclIPV4ACECounterLabel"),
        ("CISCO-ACL-MIB", "caAclIPV4ACERemark"),
        ("CISCO-ACL-MIB", "caAclIPV4ACERowStatus"))
)
if mibBuilder.loadTexts:
    caAclIPV4ACLMIBACEGroup.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV4ACLMIBACEGroup.setDescription("This group is a collection of objects providing IPV4 ACE feature.")

caAclIPV6ACLMIBACEGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 2, 1, 2, 3)
)
caAclIPV6ACLMIBACEGroup.setObjects(
      *(("CISCO-ACL-MIB", "caAclIPV6ACEAction"),
        ("CISCO-ACL-MIB", "caAclIPV6ACEProtocol"),
        ("CISCO-ACL-MIB", "caAclIPV6ACESourceAddress"),
        ("CISCO-ACL-MIB", "caAclIPV6ACESourcePrefixLength"),
        ("CISCO-ACL-MIB", "caAclIPV6ACESourceNetworkGroup"),
        ("CISCO-ACL-MIB", "caAclIPV6ACESourcePortOperator"),
        ("CISCO-ACL-MIB", "caAclIPV6ACESourcePort"),
        ("CISCO-ACL-MIB", "caAclIPV6ACESourcePortUpper"),
        ("CISCO-ACL-MIB", "caAclIPV6ACESourcePortGroup"),
        ("CISCO-ACL-MIB", "caAclIPV6ACEDestinationAddress"),
        ("CISCO-ACL-MIB", "caAclIPV6ACEDestinationPrefixLength"),
        ("CISCO-ACL-MIB", "caAclIPV6ACEDestinationNetworkGroup"),
        ("CISCO-ACL-MIB", "caAclIPV6ACEDestinationPortOperator"),
        ("CISCO-ACL-MIB", "caAclIPV6ACEDestinationPort"),
        ("CISCO-ACL-MIB", "caAclIPV6ACEDestinationPortUpper"),
        ("CISCO-ACL-MIB", "caAclIPV6ACEDestinationPortGroup"),
        ("CISCO-ACL-MIB", "caAclIPV6ACETcpFlagsValue"),
        ("CISCO-ACL-MIB", "caAclIPV6ACETcpFlagsMask"),
        ("CISCO-ACL-MIB", "caAclIPV6ACETcpFlagsMatchType"),
        ("CISCO-ACL-MIB", "caAclIPV6ACETrafficClassValue"),
        ("CISCO-ACL-MIB", "caAclIPV6ACELogOption"),
        ("CISCO-ACL-MIB", "caAclIPV6ACECounterLabel"),
        ("CISCO-ACL-MIB", "caAclIPV6ACERemark"),
        ("CISCO-ACL-MIB", "caAclIPV6ACERowStatus"))
)
if mibBuilder.loadTexts:
    caAclIPV6ACLMIBACEGroup.setStatus("current")
if mibBuilder.loadTexts:
    caAclIPV6ACLMIBACEGroup.setDescription("This group is a collection of objects providing IPV6 ACE feature.")

caAclMIBAccessGroupCfgGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 2, 1, 2, 4)
)
caAclMIBAccessGroupCfgGroup.setObjects(
      *(("CISCO-ACL-MIB", "caAclAccessGroupACL"),
        ("CISCO-ACL-MIB", "caAclAccessGroupRowStatus"))
)
if mibBuilder.loadTexts:
    caAclMIBAccessGroupCfgGroup.setStatus("current")
if mibBuilder.loadTexts:
    caAclMIBAccessGroupCfgGroup.setDescription("This group contains the objects describing the access group configuration.")

caAclMIBCounterGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 2, 1, 2, 5)
)
caAclMIBCounterGroup.setObjects(
      *(("CISCO-ACL-MIB", "caAclIntfStatsPackets"),
        ("CISCO-ACL-MIB", "caAclIntfStatsOctets"))
)
if mibBuilder.loadTexts:
    caAclMIBCounterGroup.setStatus("current")
if mibBuilder.loadTexts:
    caAclMIBCounterGroup.setDescription("This group contains the objects describing the ACE counter label.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

caAclMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 808, 2, 1, 1, 1)
)
caAclMIBCompliance.setObjects(
      *(("CISCO-ACL-MIB", "caAclMIBCfgGroup"),
        ("CISCO-ACL-MIB", "caAclMIBAccessGroupCfgGroup"),
        ("CISCO-ACL-MIB", "caAclIPV4ACLMIBACEGroup"),
        ("CISCO-ACL-MIB", "caAclIPV6ACLMIBACEGroup"),
        ("CISCO-ACL-MIB", "caAclMIBCounterGroup"))
)
if mibBuilder.loadTexts:
    caAclMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caAclMIBCompliance.setDescription("This compliance statement specifies the minimal requirements that an implementation must meet in order to claim full compliance with the definitions of the C-ACL-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ACL-MIB",
    **{"CaAclTrafficDirection": CaAclTrafficDirection,
       "CaAclACLIndex": CaAclACLIndex,
       "CaAclSequenceNumber": CaAclSequenceNumber,
       "CaAclPortOperator": CaAclPortOperator,
       "CaAclAction": CaAclAction,
       "CaAclLogOption": CaAclLogOption,
       "CaAclTcpFlagsMatch": CaAclTcpFlagsMatch,
       "CaAclPrecedenceValue": CaAclPrecedenceValue,
       "ciscoACLMIB": ciscoACLMIB,
       "caAclMIBObjects": caAclMIBObjects,
       "caAclConfiguration": caAclConfiguration,
       "caAclCfgTable": caAclCfgTable,
       "caAclCfgTableEntry": caAclCfgTableEntry,
       "caAclIndex": caAclIndex,
       "caAclAddressType": caAclAddressType,
       "caAclName": caAclName,
       "caAclRowStatus": caAclRowStatus,
       "caAclIPV4ACECfgTable": caAclIPV4ACECfgTable,
       "caAclIPV4ACECfgTableEntry": caAclIPV4ACECfgTableEntry,
       "caAclIPV4ACESequenceNumber": caAclIPV4ACESequenceNumber,
       "caAclIPV4ACEAction": caAclIPV4ACEAction,
       "caAclIPV4ACEProtocol": caAclIPV4ACEProtocol,
       "caAclIPV4ACESourceAddress": caAclIPV4ACESourceAddress,
       "caAclIPV4ACESourceWildCardMask": caAclIPV4ACESourceWildCardMask,
       "caAclIPV4ACESourceNetworkGroup": caAclIPV4ACESourceNetworkGroup,
       "caAclIPV4ACESourcePortOperator": caAclIPV4ACESourcePortOperator,
       "caAclIPV4ACESourcePort": caAclIPV4ACESourcePort,
       "caAclIPV4ACESourcePortUpper": caAclIPV4ACESourcePortUpper,
       "caAclIPV4ACESourcePortGroup": caAclIPV4ACESourcePortGroup,
       "caAclIPV4ACEDestinationAddress": caAclIPV4ACEDestinationAddress,
       "caAclIPV4ACEDestinationWildCardMask": caAclIPV4ACEDestinationWildCardMask,
       "caAclIPV4ACEDestinationNetworkGroup": caAclIPV4ACEDestinationNetworkGroup,
       "caAclIPV4ACEDestinationPortOperator": caAclIPV4ACEDestinationPortOperator,
       "caAclIPV4ACEDestinationPort": caAclIPV4ACEDestinationPort,
       "caAclIPV4ACEDestinationPortUpper": caAclIPV4ACEDestinationPortUpper,
       "caAclIPV4ACEDestinationPortGroup": caAclIPV4ACEDestinationPortGroup,
       "caAclIPV4ACEDscpValue": caAclIPV4ACEDscpValue,
       "caAclIPV4ACETcpFlagsValue": caAclIPV4ACETcpFlagsValue,
       "caAclIPV4ACETcpFlagsMask": caAclIPV4ACETcpFlagsMask,
       "caAclIPV4ACETcpFlagsMatchType": caAclIPV4ACETcpFlagsMatchType,
       "caAclIPV4ACETosValue": caAclIPV4ACETosValue,
       "caAclIPV4ACEPrecedenceValue": caAclIPV4ACEPrecedenceValue,
       "caAclIPV4ACELogOption": caAclIPV4ACELogOption,
       "caAclIPV4ACECounterLabel": caAclIPV4ACECounterLabel,
       "caAclIPV4ACERemark": caAclIPV4ACERemark,
       "caAclIPV4ACERowStatus": caAclIPV4ACERowStatus,
       "caAclIPV6ACECfgTable": caAclIPV6ACECfgTable,
       "caAclIPV6ACECfgTableEntry": caAclIPV6ACECfgTableEntry,
       "caAclIPV6ACESequenceNumber": caAclIPV6ACESequenceNumber,
       "caAclIPV6ACEAction": caAclIPV6ACEAction,
       "caAclIPV6ACEProtocol": caAclIPV6ACEProtocol,
       "caAclIPV6ACESourceAddress": caAclIPV6ACESourceAddress,
       "caAclIPV6ACESourcePrefixLength": caAclIPV6ACESourcePrefixLength,
       "caAclIPV6ACESourceNetworkGroup": caAclIPV6ACESourceNetworkGroup,
       "caAclIPV6ACESourcePortOperator": caAclIPV6ACESourcePortOperator,
       "caAclIPV6ACESourcePort": caAclIPV6ACESourcePort,
       "caAclIPV6ACESourcePortUpper": caAclIPV6ACESourcePortUpper,
       "caAclIPV6ACESourcePortGroup": caAclIPV6ACESourcePortGroup,
       "caAclIPV6ACEDestinationAddress": caAclIPV6ACEDestinationAddress,
       "caAclIPV6ACEDestinationPrefixLength": caAclIPV6ACEDestinationPrefixLength,
       "caAclIPV6ACEDestinationNetworkGroup": caAclIPV6ACEDestinationNetworkGroup,
       "caAclIPV6ACEDestinationPortOperator": caAclIPV6ACEDestinationPortOperator,
       "caAclIPV6ACEDestinationPort": caAclIPV6ACEDestinationPort,
       "caAclIPV6ACEDestinationPortUpper": caAclIPV6ACEDestinationPortUpper,
       "caAclIPV6ACEDestinationPortGroup": caAclIPV6ACEDestinationPortGroup,
       "caAclIPV6ACETrafficClassValue": caAclIPV6ACETrafficClassValue,
       "caAclIPV6ACETcpFlagsValue": caAclIPV6ACETcpFlagsValue,
       "caAclIPV6ACETcpFlagsMask": caAclIPV6ACETcpFlagsMask,
       "caAclIPV6ACETcpFlagsMatchType": caAclIPV6ACETcpFlagsMatchType,
       "caAclIPV6ACELogOption": caAclIPV6ACELogOption,
       "caAclIPV6ACECounterLabel": caAclIPV6ACECounterLabel,
       "caAclIPV6ACERemark": caAclIPV6ACERemark,
       "caAclIPV6ACERowStatus": caAclIPV6ACERowStatus,
       "caAclAccessGroupCfgTable": caAclAccessGroupCfgTable,
       "caAclAccessGroupCfgEntry": caAclAccessGroupCfgEntry,
       "caAclAccessGroupACL": caAclAccessGroupACL,
       "caAclAccessGroupCfgAddressType": caAclAccessGroupCfgAddressType,
       "caAclAccessGroupDirection": caAclAccessGroupDirection,
       "caAclAccessGroupSequenceNumber": caAclAccessGroupSequenceNumber,
       "caAclAccessGroupRowStatus": caAclAccessGroupRowStatus,
       "caAclStats": caAclStats,
       "caAclLabelIntfStatsTable": caAclLabelIntfStatsTable,
       "caAclLabelIntfStatsEntry": caAclLabelIntfStatsEntry,
       "caAclIntfStatsCounterLabelName": caAclIntfStatsCounterLabelName,
       "caAclIntfStatsPackets": caAclIntfStatsPackets,
       "caAclIntfStatsOctets": caAclIntfStatsOctets,
       "caAclMIBConformance": caAclMIBConformance,
       "caAclMIBACEConform": caAclMIBACEConform,
       "caAclMIBACECompliances": caAclMIBACECompliances,
       "caAclMIBCompliance": caAclMIBCompliance,
       "caAclMIBCfgGroups": caAclMIBCfgGroups,
       "caAclMIBCfgGroup": caAclMIBCfgGroup,
       "caAclIPV4ACLMIBACEGroup": caAclIPV4ACLMIBACEGroup,
       "caAclIPV6ACLMIBACEGroup": caAclIPV6ACLMIBACEGroup,
       "caAclMIBAccessGroupCfgGroup": caAclMIBAccessGroupCfgGroup,
       "caAclMIBCounterGroup": caAclMIBCounterGroup}
)
