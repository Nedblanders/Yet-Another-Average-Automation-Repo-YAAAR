# SNMP MIB module (CISCO-SUBSCRIBER-SESSION-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SUBSCRIBER-SESSION-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:06:17 2026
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

(CbpElementName,) = mibBuilder.importSymbols(
    "CISCO-CBP-TC-MIB",
    "CbpElementName")

(DynamicTemplateName,) = mibBuilder.importSymbols(
    "CISCO-DYNAMIC-TEMPLATE-TC-MIB",
    "DynamicTemplateName")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(SubSessionIdentities,
 SubSessionIdentity,
 SubscriberAcctSessionId,
 SubscriberCircuitId,
 SubscriberDhcpClass,
 SubscriberDnis,
 SubscriberDomain,
 SubscriberLabel,
 SubscriberLocationName,
 SubscriberMediaType,
 SubscriberNasPort,
 SubscriberPbhk,
 SubscriberProtocolType,
 SubscriberRemoteId,
 SubscriberServiceName,
 SubscriberTunnelName,
 SubscriberUsername,
 SubscriberVRF) = mibBuilder.importSymbols(
    "CISCO-SUBSCRIBER-IDENTITY-TC-MIB",
    "SubSessionIdentities",
    "SubSessionIdentity",
    "SubscriberAcctSessionId",
    "SubscriberCircuitId",
    "SubscriberDhcpClass",
    "SubscriberDnis",
    "SubscriberDomain",
    "SubscriberLabel",
    "SubscriberLocationName",
    "SubscriberMediaType",
    "SubscriberNasPort",
    "SubscriberPbhk",
    "SubscriberProtocolType",
    "SubscriberRemoteId",
    "SubscriberServiceName",
    "SubscriberTunnelName",
    "SubscriberUsername",
    "SubscriberVRF")

(SubSessionRedundancyMode,
 SubSessionState,
 SubSessionType) = mibBuilder.importSymbols(
    "CISCO-SUBSCRIBER-SESSION-TC-MIB",
    "SubSessionRedundancyMode",
    "SubSessionState",
    "SubSessionType")

(PhysicalIndex,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "PhysicalIndex")

(InterfaceIndex,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "ifIndex")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

(PerfCurrentCount,
 PerfIntervalCount,
 PerfTotalCount) = mibBuilder.importSymbols(
    "PerfHist-TC-MIB",
    "PerfCurrentCount",
    "PerfIntervalCount",
    "PerfTotalCount")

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
 StorageType,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoSubscriberSessionMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 786)
)
if mibBuilder.loadTexts:
    ciscoSubscriberSessionMIB.setRevisions(
        ("2012-08-08 00:00",
         "2012-03-12 00:00",
         "2011-09-12 00:00")
    )
if mibBuilder.loadTexts:
    ciscoSubscriberSessionMIB.setLastUpdated("201208080000Z")
if mibBuilder.loadTexts:
    ciscoSubscriberSessionMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSubscriberSessionMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoSubscriberSessionMIB.setDescription("This MIB defines objects describing subscriber sessions, or more specifically, subscriber sessions terminated by a RAS. A subscriber session consists of the traffic between a CPE and a NAS, as illustrated in the diagram below. Service Access Provider Network Network +--+ +---+ +--+ { } +---+ { } |PC+--+CPE+--+AN+--{ }--+NAS+--{ } +--+ +---+ +--+ { } +---+ { } | | |<--------------->| subscriber session A subscriber session behaves according to the FSM illustrated below. +-----------------+ +--->| DISCONNECTED |<-------+ | +--------+--------+ | | | | | failed | initiated | disconnect | V | | +-----------------+ | +----+ PENDING +--------+ +--------+--------+ | | | | established | V | +----------------------------+ | | UP | | | +---+ | +-----------------+ | | | UNAUTHENTICATED | | | +--------+--------+ | | | | | | authenticated | | V | | +-----------------+ | | | AUTHENTICATED | | | +-----------------+ | | | +----------------------------+ A subscriber session in the DISCONNECTED state technically doesn't exist; that is, the system does not maintain a context to describe a disconnected subscriber session. Once the system detects the initiation of a subscriber session, then it creates a context and places the subscriber session in the PENDING state. The initiation of a subscriber session can occur either through provisioning or the reception of a packet. In the PENDING state, a system does not forward subscriber traffic. A pending subscriber session can become DISCONNECTED if it fails to come up (e.g., a timeout) or if the system or the subscriber explicitly terminates the subscriber session. A pending subscriber session can become UP if the system successfully configures and applies any relevant policies. Once in the UP state, a system forwards subscriber traffic. A operationally UP subscriber session can become DISCONNECTED if either system or the subscriber terminates it. A operationally UP subscriber session can either be UNAUTHENTICATED or AUTHENTICATED. When the system is in the process of checking a the credentials associated with a subscriber session, it is in the UNAUTHENTICATED state. When the system successfully completes this process, it transitions the subscriber session to the AUTHENTICATED state. If the process fails, then the system terminates the subscriber session. Besides describing individual subscriber sessions, this MIB module provides an EMS/NMS with the means to perform the following functions: 1) Enumerate subscriber sessions by ifIndex. 2) Enumerate subscriber sessions by subscriber session type and ifIndex. 3) Monitor aggregated statistics relating to subscriber sessions: a. System-wide b. System-wide by subscriber session type c. Per node d. Per node by subscriber session type 4) Collect 15-minute aggregated performance data history relating to subscriber sessions: a. System-wide b. System-wide by subscriber session type c. Per node d. Per node by subscriber session type 5) Submit a query for a report containing those subscriber sessions that match a specified identity match criteria. 6) Terminate those subscriber session that match a specified identify match criteria. GLOSSARY ======== Access Concentrator See NAS. Access Network The network that provides connectivity between a AN and NAS. An access network may provide L2 or L3 connectivity. If the access network provide L2 connectivity, it may switch traffic or tunnel it through a MPLS or IP network. AN (Access Node) A device (e.g., a DSLAM) that multiplexes or switches traffic between many CPEs and an access network. BRAS (Broadband Remote Access Server) See NAS. CPE (Customer Premise Equipment) A device (e.g., a DSL modem) that connects a customer's network to an AN. DHCP (Dynamic Host Configuration Protocol) The protocol that provides a framework for transacting configuration information to devices on an IP network, as specified by RFC-2131. NAS (Network Access Server) A device that switches or routes traffic between subscriber sessions and service provider networks. Network Service Access to the Internet backbone, voice, video, or other content. Node A physical entity capable of maintaining a subscriber session within a distributed system. The notion of a node is not applicable to a centralized system. PADI (PPPoE Active Discovery Initiation) A subscriber broadcasts a PADI packet to start the process of discovering access concentrators capable of serving it. PADO (PPPoE Active Discovery Offer) The packet sent by an access concentrator to a subscriber indicating that it can serve the subscriber. PADR (PPPoE Active Discovery Request) The packet sent by a subscriber to an access concentrator requesting a PPPoE connection. PADS (PPPoE Active Discovery Session-confirmation) The packet sent by an access concentrator to a subscriber confirming the request for a PPPoE connection. Once this packet has been sent, then the PPP can proceed as specified by RFC-1661. PADT (PPPoE Active Discovery Terminate) The packet indicating that a PPPoE connection has been terminated. Either the subscriber or the access concentrator can send this packet. PPP (Point-to-Point Protocol) The standard method for transporting multi-protocol datagrams over point-to-point links, as defined by RFC-1661. The PPP specifies the encapsulation for these datagrams and the protocols necessary for establishing, configuring, and maintaining connectivity. PPPoE (Point-to-Point Protocol over Ethernet) The protocol and encapsulation necessary to support a PPP connection over an Ethernet connection, as defined by IETF RFC-2516. Service Provider Network The network that provides connectivity between a NAS and a network service. Subscriber A customer of a network service. Subscriber Session A context maintained by a NAS for the purpose of classifying a subscriber's traffic, maintaining a subscriber's identity, applying configuration and policies, and maintaining statistics. For more information on the types of subscriber sessions, see the CISCO-SUBSCRIBER-SESSION-TC-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



class SubscriberJobIdentifier(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "An arbitrary positive, integer-value uniquely identifying a subscriber session job."


class SubscriberJobIdentifierOrZero(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention serves as an extension of the SubscriberJobIdentifier textual convention, which permits the value '0'. The use of the value '0' is specific to an object, thus requiring the descriptive text associated with the object to describe the semantics of its use."


# MIB Managed Objects in the order of their OIDs

_CiscoSubscriberSessionMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoSubscriberSessionMIBNotifs = _CiscoSubscriberSessionMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 0)
)
_CiscoSubscriberSessionMIBObjects_ObjectIdentity = ObjectIdentity
ciscoSubscriberSessionMIBObjects = _CiscoSubscriberSessionMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1)
)
_CsubSession_ObjectIdentity = ObjectIdentity
csubSession = _CsubSession_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1)
)
_CsubSessionTable_Object = MibTable
csubSessionTable = _CsubSessionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1)
)
if mibBuilder.loadTexts:
    csubSessionTable.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionTable.setDescription("This table describes a list of subscriber sessions currently maintained by the system. This table has a sparse dependent relationship on the ifTable, containing a row for each interface having an interface type describing a subscriber session.")
_CsubSessionEntry_Object = MibTableRow
csubSessionEntry = _CsubSessionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1)
)
csubSessionEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    csubSessionEntry.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionEntry.setDescription("This entry contains data describing a subscriber sessions, including its state, configuration, and collected identities. An entry exists for a corresponding entry in the ifTable describing a subscriber session. Currently, subscriber sessions must have one of the following ifType values: 'ppp' 'ipSubscriberSession' 'l2SubscriberSession' The system creates an entry when it establishes a subscriber session. Likewise, the system destroys an entry when it terminates the corresponding subscriber session.")
_CsubSessionType_Type = SubSessionType
_CsubSessionType_Object = MibTableColumn
csubSessionType = _CsubSessionType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 1),
    _CsubSessionType_Type()
)
csubSessionType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionType.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionType.setDescription("This object indicates the type of subscriber session.")


class _CsubSessionIpAddrAssignment_Type(Integer32):
    """Custom type csubSessionIpAddrAssignment based on Integer32"""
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
        *(("none", 1),
          ("other", 2),
          ("static", 3),
          ("localPool", 4),
          ("dhcpv4", 5),
          ("dhcpv6", 6),
          ("userProfileIpAddr", 7),
          ("userProfileIpSubnet", 8),
          ("userProfileNamedPool", 9))
    )


_CsubSessionIpAddrAssignment_Type.__name__ = "Integer32"
_CsubSessionIpAddrAssignment_Object = MibTableColumn
csubSessionIpAddrAssignment = _CsubSessionIpAddrAssignment_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 2),
    _CsubSessionIpAddrAssignment_Type()
)
csubSessionIpAddrAssignment.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionIpAddrAssignment.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionIpAddrAssignment.setDescription("This object indicates how the system assigns IP addresses to the subscriber: 'none' The system does not an involvement in (or is it aware of) the assignment an subscriber IP addresses. For example, a system does not have an involvement in the assignment of subscriber IP addresses for IP interface subscriber sessions. 'other' The system assigns subscriber IP addresses using a method not recognized by this MIB module. 'static' Subscriber IP addresses have been configured correctly for the service domain. The system does not have an involvement in the assignment of the IP address. 'localPool' The system assigns subscriber IP addresses from a locally configured pool of IP addresses. 'dhcpv4' The system assigns subscriber IP addresses are using the DHCPv4. 'dhcpv6' The system assigns subscriber IP addresses using the DHCPv6. 'userProfileIpAddr' The system assigns subscriber IP addresses from a user profile. 'userProfileIpSubnet' The system assigns the subscriber an IP subnet from a user profile. 'userProfileNamedPool' The system assigns subscriber IP addresses from a locally configured named pool specified by a user profile.")
_CsubSessionState_Type = SubSessionState
_CsubSessionState_Object = MibTableColumn
csubSessionState = _CsubSessionState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 3),
    _CsubSessionState_Type()
)
csubSessionState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionState.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionState.setDescription("This object indicates the operational state of the subscriber session.")
_CsubSessionAuthenticated_Type = TruthValue
_CsubSessionAuthenticated_Object = MibTableColumn
csubSessionAuthenticated = _CsubSessionAuthenticated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 4),
    _CsubSessionAuthenticated_Type()
)
csubSessionAuthenticated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionAuthenticated.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionAuthenticated.setDescription("This object indicates whether the system has successfully authenticated the subscriber session. 'false' The subscriber session is operationally up, but in the UNAUTHENTICATED state. 'true' The subscriber session is operationally up, but in the AUTHENTICATED state.")
_CsubSessionRedundancyMode_Type = SubSessionRedundancyMode
_CsubSessionRedundancyMode_Object = MibTableColumn
csubSessionRedundancyMode = _CsubSessionRedundancyMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 5),
    _CsubSessionRedundancyMode_Type()
)
csubSessionRedundancyMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionRedundancyMode.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionRedundancyMode.setDescription("This object indicates the redundancy mode in which the subscriber session is operating.")
_CsubSessionCreationTime_Type = DateAndTime
_CsubSessionCreationTime_Object = MibTableColumn
csubSessionCreationTime = _CsubSessionCreationTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 6),
    _CsubSessionCreationTime_Type()
)
csubSessionCreationTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionCreationTime.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionCreationTime.setDescription("This object indicates when the subscriber session was created (i.e., when the subscriber session was initiated).")
_CsubSessionDerivedCfg_Type = DynamicTemplateName
_CsubSessionDerivedCfg_Object = MibTableColumn
csubSessionDerivedCfg = _CsubSessionDerivedCfg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 7),
    _CsubSessionDerivedCfg_Type()
)
csubSessionDerivedCfg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionDerivedCfg.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionDerivedCfg.setDescription("This object indicates the row in the cdtTemplateTable (defined by the CISCO-DYNAMIC-TEMPLATE-MIB) describing the derived configuration for the subscriber session. Observe that the value of cdtTemplateType corresponding to the referenced row must be 'derived'.")
_CsubSessionAvailableIdentities_Type = SubSessionIdentities
_CsubSessionAvailableIdentities_Object = MibTableColumn
csubSessionAvailableIdentities = _CsubSessionAvailableIdentities_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 8),
    _CsubSessionAvailableIdentities_Type()
)
csubSessionAvailableIdentities.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionAvailableIdentities.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionAvailableIdentities.setDescription("This object indicates the subscriber identities that the system has successfully collected for the subscriber session. Each bit in this bit string corresponds to a column in this table. If the bit is '0', then the value of the corresponding column is invalid. If the bit is '1', then the value of the corresponding column represents the value of the subscriber identity collected by the system. The following list specifies the mappings between the bits and the columns: 'subscriberLabel' => csubSessionSubscriberLabel 'macAddress' => csubSessionMacAddress 'nativeVrf' => csubSessionNativeVrf 'nativeIpAddress' => csubSessionNativeIpAddrType, csubSessionNativeIpAddr, csubSessionNativeIpMask 'nativeIpAddress2'=> csubSessionNativeIpAddrType2, csubSessionNativeIpAddr2, csubSessionNativeIpMask2 'domainVrf' => csubSessionDomainVrf 'domainIpAddress' => csubSessionDomainIpAddrType, csubSessionDomainIpAddr, csubSessionDomainIpMask 'pbhk' => csubSessionPbhk 'remoteId' => csubSessionRemoteId 'circuitId' => csubSessionCircuitId 'nasPort' => csubSessionNasPort 'domain' => csubSessionDomain 'username' => csubSessionUsername 'acctSessionId' => csubSessionAcctSessionId 'dnis' => csubSessionDnis 'media' => csubSessionMedia 'mlpNegotiated' => csubSessionMlpNegotiated 'protocol' => csubSessionProtocol 'dhcpClass' => csubSessionDhcpClass 'tunnelName' => csubSessionTunnelName Observe that the bit 'ifIndex' should always be '1'. This identity maps to the ifIndex assigned to the subscriber session. Observe that the bit 'serviceName' maps to one or more instance of ccbptPolicyMap (defined by the CISCO-CBP-TARGET-MIB).")
_CsubSessionSubscriberLabel_Type = SubscriberLabel
_CsubSessionSubscriberLabel_Object = MibTableColumn
csubSessionSubscriberLabel = _CsubSessionSubscriberLabel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 9),
    _CsubSessionSubscriberLabel_Type()
)
csubSessionSubscriberLabel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionSubscriberLabel.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionSubscriberLabel.setDescription("This object indicates a positive integer-value uniquely identifying the subscriber session within the scope of the system. This column is valid only if the 'subscriberLabel' bit of the corresponding instance of csubSessionAvailableIdentities is '1'.")
_CsubSessionMacAddress_Type = MacAddress
_CsubSessionMacAddress_Object = MibTableColumn
csubSessionMacAddress = _CsubSessionMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 10),
    _CsubSessionMacAddress_Type()
)
csubSessionMacAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionMacAddress.setDescription("This object indicates the MAC address of the subscriber. This column is valid only if the 'macAddress' bit of the corresponding instance of csubSessionAvailableIdentities is '1'.")
_CsubSessionNativeVrf_Type = SubscriberVRF
_CsubSessionNativeVrf_Object = MibTableColumn
csubSessionNativeVrf = _CsubSessionNativeVrf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 11),
    _CsubSessionNativeVrf_Type()
)
csubSessionNativeVrf.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionNativeVrf.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionNativeVrf.setDescription("This object indicates the VRF originating the subscriber session. This column is valid only if the 'nativeVrf' bit of the corresponding instance of csubSessionAvailableIdentities is '1'.")
_CsubSessionNativeIpAddrType_Type = InetAddressType
_CsubSessionNativeIpAddrType_Object = MibTableColumn
csubSessionNativeIpAddrType = _CsubSessionNativeIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 12),
    _CsubSessionNativeIpAddrType_Type()
)
csubSessionNativeIpAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionNativeIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionNativeIpAddrType.setDescription("This object indicates the type of IP address assigned to the subscriber on the customer-facing side of the system. This column is valid only if the 'nativeIpAddress' bit of the corresponding instance of csubSessionAvailableIdentities is '1'.")
_CsubSessionNativeIpAddr_Type = InetAddress
_CsubSessionNativeIpAddr_Object = MibTableColumn
csubSessionNativeIpAddr = _CsubSessionNativeIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 13),
    _CsubSessionNativeIpAddr_Type()
)
csubSessionNativeIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionNativeIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionNativeIpAddr.setDescription("This object indicates the IP address assigned to the subscriber on the customer-facing side of the system. This column is valid only if the 'nativeIpAddress' bit of the corresponding instance of csubSessionAvailableIdentities is '1'.")
_CsubSessionNativeIpMask_Type = InetAddress
_CsubSessionNativeIpMask_Object = MibTableColumn
csubSessionNativeIpMask = _CsubSessionNativeIpMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 14),
    _CsubSessionNativeIpMask_Type()
)
csubSessionNativeIpMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionNativeIpMask.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionNativeIpMask.setDescription("This object indicates the corresponding mask for the IP address assigned to the subscriber on the customer-facing side of the system. This column is valid only if the 'nativeIpAddress' bit of the corresponding instance of csubSessionAvailableIdentities is '1'.")
_CsubSessionDomainVrf_Type = SubscriberVRF
_CsubSessionDomainVrf_Object = MibTableColumn
csubSessionDomainVrf = _CsubSessionDomainVrf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 15),
    _CsubSessionDomainVrf_Type()
)
csubSessionDomainVrf.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionDomainVrf.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionDomainVrf.setDescription("This object indicates the VRF to which the system transfers the subscriber session's traffic. This column is valid only if the 'domainVrf' bit of the corresponding instance of csubSessionAvailableIdentities is '1'.")
_CsubSessionDomainIpAddrType_Type = InetAddressType
_CsubSessionDomainIpAddrType_Object = MibTableColumn
csubSessionDomainIpAddrType = _CsubSessionDomainIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 16),
    _CsubSessionDomainIpAddrType_Type()
)
csubSessionDomainIpAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionDomainIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionDomainIpAddrType.setDescription("This object indicates the type of IP address assigned to the subscriber on the service-facing side of the system. This column is valid only if the 'domainIpAddress' bit of the corresponding instance of csubSessionAvailableIdentities is '1'.")
_CsubSessionDomainIpAddr_Type = InetAddress
_CsubSessionDomainIpAddr_Object = MibTableColumn
csubSessionDomainIpAddr = _CsubSessionDomainIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 17),
    _CsubSessionDomainIpAddr_Type()
)
csubSessionDomainIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionDomainIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionDomainIpAddr.setDescription("This object indicates the IP address assigned to the subscriber on the service-facing side of the system. This column is valid only if the 'domainIpAddress' bit of the corresponding instance of csubSessionAvailableIdentities is '1'.")
_CsubSessionDomainIpMask_Type = InetAddress
_CsubSessionDomainIpMask_Object = MibTableColumn
csubSessionDomainIpMask = _CsubSessionDomainIpMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 18),
    _CsubSessionDomainIpMask_Type()
)
csubSessionDomainIpMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionDomainIpMask.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionDomainIpMask.setDescription("This object indicates the corresponding mask for the IP address assigned to the subscriber on the service-facing side of the system. This column is valid only if the 'domainIpAddress' bit of the corresponding instance of csubSessionAvailableIdentities is '1'.")
_CsubSessionPbhk_Type = SubscriberPbhk
_CsubSessionPbhk_Object = MibTableColumn
csubSessionPbhk = _CsubSessionPbhk_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 19),
    _CsubSessionPbhk_Type()
)
csubSessionPbhk.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionPbhk.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionPbhk.setDescription("This object indicates the PBHK identifying the subscriber. This column is valid only if the 'pbhk' bit of the corresponding instance of csubSessionAvailableIdentities is '1'.")
_CsubSessionRemoteId_Type = SubscriberRemoteId
_CsubSessionRemoteId_Object = MibTableColumn
csubSessionRemoteId = _CsubSessionRemoteId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 20),
    _CsubSessionRemoteId_Type()
)
csubSessionRemoteId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionRemoteId.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionRemoteId.setDescription("This object indicates the Remote-Id identifying the 'calling station' or AN supporting the circuit that provides access to the subscriber. This column is valid only if the 'remoteId' bit of the corresponding instance of csubSessionAvailableIdentities is '1'.")
_CsubSessionCircuitId_Type = SubscriberCircuitId
_CsubSessionCircuitId_Object = MibTableColumn
csubSessionCircuitId = _CsubSessionCircuitId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 21),
    _CsubSessionCircuitId_Type()
)
csubSessionCircuitId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionCircuitId.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionCircuitId.setDescription("This object indicates the Circuit-Id identifying the circuit supported by the 'calling station' or AN providing access to the subscriber. This column is valid only if the 'circuitId' bit of the corresponding instance of csubSessionAvailableIdentities is '1'.")
_CsubSessionNasPort_Type = SubscriberNasPort
_CsubSessionNasPort_Object = MibTableColumn
csubSessionNasPort = _CsubSessionNasPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 22),
    _CsubSessionNasPort_Type()
)
csubSessionNasPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionNasPort.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionNasPort.setDescription("This object indicates the NAS port-identifier identifying the port on the NAS providing access to the subscriber. This column is valid only if the 'nasPort' bit of the corresponding instance of csubSessionAvailableIdentities is '1'.")
_CsubSessionDomain_Type = SubscriberDomain
_CsubSessionDomain_Object = MibTableColumn
csubSessionDomain = _CsubSessionDomain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 23),
    _CsubSessionDomain_Type()
)
csubSessionDomain.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionDomain.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionDomain.setDescription("This object indicates the domain associated with the subscriber. This column is valid only if the 'domain' bit of the corresponding instance of csubSessionAvailableIdentities is '1'.")
_CsubSessionUsername_Type = SubscriberUsername
_CsubSessionUsername_Object = MibTableColumn
csubSessionUsername = _CsubSessionUsername_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 24),
    _CsubSessionUsername_Type()
)
csubSessionUsername.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionUsername.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionUsername.setDescription("This object indicates the username identifying the subscriber. This column is valid only if the 'username' bit of the corresponding instance of csubSessionAvailableIdentities is '1'.")
_CsubSessionAcctSessionId_Type = SubscriberAcctSessionId
_CsubSessionAcctSessionId_Object = MibTableColumn
csubSessionAcctSessionId = _CsubSessionAcctSessionId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 25),
    _CsubSessionAcctSessionId_Type()
)
csubSessionAcctSessionId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionAcctSessionId.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionAcctSessionId.setDescription("This object indicates the accounting session identifier assigned to the subscriber session. This column is valid only if the 'accountingSid' bit of the corresponding instance of csubSessionAvailableIdentities is '1'.")
_CsubSessionDnis_Type = SubscriberDnis
_CsubSessionDnis_Object = MibTableColumn
csubSessionDnis = _CsubSessionDnis_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 26),
    _CsubSessionDnis_Type()
)
csubSessionDnis.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionDnis.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionDnis.setDescription("This object indicates the DNIS number dialed by the subscriber to access the 'calling station' or AN. This column is valid only if the 'dnis' bit of the corresponding instance of csubSessionAvailableIdentities is '1'.")
_CsubSessionMedia_Type = SubscriberMediaType
_CsubSessionMedia_Object = MibTableColumn
csubSessionMedia = _CsubSessionMedia_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 27),
    _CsubSessionMedia_Type()
)
csubSessionMedia.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionMedia.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionMedia.setDescription("This object indicates the type of media providing access to the subscriber. This column is valid only if the 'media' bit of the corresponding instance of csubSessionAvailableIdentities is '1'.")
_CsubSessionMlpNegotiated_Type = TruthValue
_CsubSessionMlpNegotiated_Object = MibTableColumn
csubSessionMlpNegotiated = _CsubSessionMlpNegotiated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 28),
    _CsubSessionMlpNegotiated_Type()
)
csubSessionMlpNegotiated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionMlpNegotiated.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionMlpNegotiated.setDescription("This object indicates whether the subscriber session was established using multi-link PPP negotiation. This column is valid only if the 'mlpNegotiated' bit of the corresponding instance of csubSessionAvailableIdentities is '1'.")
_CsubSessionProtocol_Type = SubscriberProtocolType
_CsubSessionProtocol_Object = MibTableColumn
csubSessionProtocol = _CsubSessionProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 29),
    _CsubSessionProtocol_Type()
)
csubSessionProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionProtocol.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionProtocol.setDescription("This object indicates the type of protocol providing access to the subscriber. This column is valid only if the 'protocol' bit of the corresponding instance of csubSessionAvailableIdentities is '1'.")
_CsubSessionDhcpClass_Type = SubscriberDhcpClass
_CsubSessionDhcpClass_Object = MibTableColumn
csubSessionDhcpClass = _CsubSessionDhcpClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 30),
    _CsubSessionDhcpClass_Type()
)
csubSessionDhcpClass.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionDhcpClass.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionDhcpClass.setDescription("This object indicates the name of the class matching the DHCP DISCOVER message received from the subscriber. This column is valid only if the 'dhcpClass' bit of the corresponding instance of csubSessionAvailableIdentities is '1'.")
_CsubSessionTunnelName_Type = SubscriberTunnelName
_CsubSessionTunnelName_Object = MibTableColumn
csubSessionTunnelName = _CsubSessionTunnelName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 31),
    _CsubSessionTunnelName_Type()
)
csubSessionTunnelName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionTunnelName.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionTunnelName.setDescription("This object indicates the name of the VPDN used to carry the subscriber session to the system. This column is valid only if the 'tunnelName' bit of the corresponding instance of csubSessionAvailableIdentities is '1'.")
_CsubSessionLocationIdentifier_Type = SubscriberLocationName
_CsubSessionLocationIdentifier_Object = MibTableColumn
csubSessionLocationIdentifier = _CsubSessionLocationIdentifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 32),
    _CsubSessionLocationIdentifier_Type()
)
csubSessionLocationIdentifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionLocationIdentifier.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionLocationIdentifier.setDescription("This object indicates the location of the subscriber")
_CsubSessionServiceIdentifier_Type = SubscriberServiceName
_CsubSessionServiceIdentifier_Object = MibTableColumn
csubSessionServiceIdentifier = _CsubSessionServiceIdentifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 33),
    _CsubSessionServiceIdentifier_Type()
)
csubSessionServiceIdentifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionServiceIdentifier.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionServiceIdentifier.setDescription("This object indicates the name used to identify the services subscribed by a particular session.")
_CsubSessionLastChanged_Type = DateAndTime
_CsubSessionLastChanged_Object = MibTableColumn
csubSessionLastChanged = _CsubSessionLastChanged_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 34),
    _CsubSessionLastChanged_Type()
)
csubSessionLastChanged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionLastChanged.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionLastChanged.setDescription("This object indicates when the subscriber session is updated with new policy information.")
_CsubSessionNativeIpAddrType2_Type = InetAddressType
_CsubSessionNativeIpAddrType2_Object = MibTableColumn
csubSessionNativeIpAddrType2 = _CsubSessionNativeIpAddrType2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 35),
    _CsubSessionNativeIpAddrType2_Type()
)
csubSessionNativeIpAddrType2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionNativeIpAddrType2.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionNativeIpAddrType2.setDescription("This object indicates the type of IP address assigned to the subscriber on the customer-facing side of the system. This column is valid only if the 'nativeIpAddress' bit of the corresponding instance of csubSessionAvailableIdentities is '1'. In Dual stack scenarios both 'csubSessionNativeIpAddrType' and 'csubSessionNativeIpAddrType2' will be valid")
_CsubSessionNativeIpAddr2_Type = InetAddress
_CsubSessionNativeIpAddr2_Object = MibTableColumn
csubSessionNativeIpAddr2 = _CsubSessionNativeIpAddr2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 36),
    _CsubSessionNativeIpAddr2_Type()
)
csubSessionNativeIpAddr2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionNativeIpAddr2.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionNativeIpAddr2.setDescription("This object indicates the IP address assigned to the subscriber on the customer-facing side of the system. This column is valid only if the 'nativeIpAddress' bit of the corresponding instance of csubSessionAvailableIdentities is '1'.")
_CsubSessionNativeIpMask2_Type = InetAddress
_CsubSessionNativeIpMask2_Object = MibTableColumn
csubSessionNativeIpMask2 = _CsubSessionNativeIpMask2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 1, 1, 37),
    _CsubSessionNativeIpMask2_Type()
)
csubSessionNativeIpMask2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionNativeIpMask2.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionNativeIpMask2.setDescription("This object indicates the corresponding mask for the IP address assigned to the subscriber on the customer-facing side of the system. This column is valid only if the 'nativeIpAddress' bit of the corresponding instance of csubSessionAvailableIdentities is '1'.")
_CsubSessionByTypeTable_Object = MibTable
csubSessionByTypeTable = _CsubSessionByTypeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 2)
)
if mibBuilder.loadTexts:
    csubSessionByTypeTable.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionByTypeTable.setDescription("This table describes a list of subscriber sessions currently maintained by the system. The tables sorts the subscriber sessions first by the subscriber session's type and second by the ifIndex assigned to the subscriber session.")
_CsubSessionByTypeEntry_Object = MibTableRow
csubSessionByTypeEntry = _CsubSessionByTypeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 2, 1)
)
csubSessionByTypeEntry.setIndexNames(
    (0, "CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionByType"),
    (0, "CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionIfIndex"),
)
if mibBuilder.loadTexts:
    csubSessionByTypeEntry.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionByTypeEntry.setDescription("This entry identifies a subscriber session. An entry exists for a corresponding entry in the ifTable describing a subscriber session. Currently, subscriber sessions must have one of the following ifType values: 'ppp' 'ipSubscriberSession' 'l2SubscriberSession' The system creates an entry when it establishes a subscriber session. Likewise, the system destroys an entry when it terminates the corresponding subscriber session.")
_CsubSessionByType_Type = SubSessionType
_CsubSessionByType_Object = MibTableColumn
csubSessionByType = _CsubSessionByType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 2, 1, 1),
    _CsubSessionByType_Type()
)
csubSessionByType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionByType.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionByType.setDescription("This object indicates the type of the subscriber session.")
_CsubSessionIfIndex_Type = InterfaceIndex
_CsubSessionIfIndex_Object = MibTableColumn
csubSessionIfIndex = _CsubSessionIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 1, 2, 1, 2),
    _CsubSessionIfIndex_Type()
)
csubSessionIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubSessionIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionIfIndex.setDescription("This object indicates the ifIndex assigned to the subscriber session.")
_CsubAggStats_ObjectIdentity = ObjectIdentity
csubAggStats = _CsubAggStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2)
)
_CsubAggStatsTable_Object = MibTable
csubAggStatsTable = _CsubAggStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1)
)
if mibBuilder.loadTexts:
    csubAggStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsTable.setDescription("This table contains sets of aggregated statistics relating to subscriber sessions, where each set has a unique scope of aggregation.")
_CsubAggStatsEntry_Object = MibTableRow
csubAggStatsEntry = _CsubAggStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1)
)
csubAggStatsEntry.setIndexNames(
    (0, "CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsPointType"),
    (0, "CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsPoint"),
    (0, "CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsSessionType"),
)
if mibBuilder.loadTexts:
    csubAggStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsEntry.setReference("A. Bierman and K. McCloghrie, 'Entity MIB (Version 3)', RFC-4133, August 2005.")
if mibBuilder.loadTexts:
    csubAggStatsEntry.setDescription("An entry contains a set of aggregated statistics relating to those subscriber sessions that fall into a 'scope of aggregation'. A 'scope of aggregation' is the set of subscriber sessions that meet specified criteria. For example, a 'scope of aggregation' may be the set of all PPPoE subscriber sessions maintained by the system. The following criteria define the 'scope of aggregation': 1) Aggregation Point type Aggregation point type identifies the format of the csubAggStatsPoint for this entry. 2) Aggregation Point 'Physical' Aggregation Point type case: In a distributed system, a 'node' represents a physical entity capable of maintaining the context representing a subscriber session. If the 'scope of aggregation' specifies a physical entity having an entPhysicalClass of 'chassis', then the set of subscriber sessions in the 'scope of aggregation' may contain the subscriber sessions maintained by all the nodes contained in the system. If the 'scope of aggregation' specifies a physical entity having an entPhysicalClass of 'module' (e.g., a line card), then the set of subscriber sessions in the 'scope of aggregation' may contain the subscriber sessions maintained by the nodes contained by the module. If the 'scope of aggregation' specifies a physical entity having an entPhysicalClass of 'cpu', then the set of subscriber sessions in the 'scope of aggregation' may contain the subscriber sessions maintained by the node running on that processor. Observe that a centralized system (i.e., a system that essentially contains a single node) can only support a 'scope of aggregation' that specifies a physical entity classified as a 'chassis'. If the scope of aggregation specifies 'interface', then the scope is the set of subscriber sessions carried by the interface identified the ifIndex value represented in the csubAggStatsPoint value. 2) Subscriber Session Type If the 'scope of aggregation' specifies the value 'all' for the subscriber session type, then the set of subscriber sessions in the 'scope of aggregation' may contain all subscriber sessions, regardless of type. If the 'scope of aggregation' specifies a value other than 'all' for the subscriber session type, then the set of subscriber sessions in the 'scope of aggregation may contain only those subscriber sessions of the specified type. Implementation Guidance ======================= A system MUST maintain a set of statistics with a 'scope of aggregation' that contains all subscriber sessions maintained by the system. The system creates this entry during the initialization of the SNMP entity. A system SHOULD maintain a set of statistics for each 'scope of aggregation' containing subscriber sessions of each subscriber session type the system is capable of providing access. If the system supports these sets of statistics, then it creates these entries during the initialization of the SNMP entity. A system MAY maintain sets of node-specific statistics. if the system supports sets of node-specific statistics, then it creates the appropriate entries upon detection of a physical entity (resulting from system restart or insertion) containing those nodes. Likewise, the system destroys these entries upon removal of the physical entity.")


class _CsubAggStatsPointType_Type(Integer32):
    """Custom type csubAggStatsPointType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("physical", 1),
          ("interface", 2))
    )


_CsubAggStatsPointType_Type.__name__ = "Integer32"
_CsubAggStatsPointType_Object = MibTableColumn
csubAggStatsPointType = _CsubAggStatsPointType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 1),
    _CsubAggStatsPointType_Type()
)
csubAggStatsPointType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csubAggStatsPointType.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsPointType.setDescription("This object indicates format of the csubAggStatsPoint for this entry. The format for the csubAggStatsPoint is as follows: csubAggStatsPointType csubAggStatsPoint ---------------------- ------------------ 'physical' PhysicalIndex 'interface' InterfaceIndex")


class _CsubAggStatsPoint_Type(Unsigned32):
    """Custom type csubAggStatsPoint based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CsubAggStatsPoint_Type.__name__ = "Unsigned32"
_CsubAggStatsPoint_Object = MibTableColumn
csubAggStatsPoint = _CsubAggStatsPoint_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 2),
    _CsubAggStatsPoint_Type()
)
csubAggStatsPoint.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csubAggStatsPoint.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsPoint.setReference("A. Bierman and K. McCloghrie, 'Entity MIB (Version 3)', RFC-4133, August 2005.")
if mibBuilder.loadTexts:
    csubAggStatsPoint.setDescription("This object should be read with csubAggStatsPointType always. This object indicates one of the determining factors affecting the 'scope of aggregation' for the set of statistics contained by the row. The value indicated by this object should be interpreted as the identifier for the point type specific base table. For point types of 'physical', the type specific base table is the entPhysicalTable and this value is a PhysicalIndex. For point types of 'interface', the type specific base table is the ifTable and this value is an InterfaceIndex. If this column indicates a physical entity which has an entPhysicalClass of 'chassis', then the 'scope of aggregation' may includes those subscriber sessions maintained by all nodes contained by the system. If this column indicates a physical entity which has an entPhysicalClass of 'module' (e.g., a line card), then the 'scope of aggregation' may include those subscriber sessions maintained by the nodes contained by the module. If this column indicates a physical entity which has an entPhysicalClass of 'cpu', then the 'scope of aggregation' may include those subscriber sessions maintained by the node running on the processor. Aggregation points with entPhysicalTable / ifTable overlap: For interfaces which map directly to physical 'port' class entities in the entPhysicalTable, the preferred representation as aggregation points is the 'physical' point type and PhysicalIndex identifier.")
_CsubAggStatsSessionType_Type = SubSessionType
_CsubAggStatsSessionType_Object = MibTableColumn
csubAggStatsSessionType = _CsubAggStatsSessionType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 3),
    _CsubAggStatsSessionType_Type()
)
csubAggStatsSessionType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csubAggStatsSessionType.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsSessionType.setDescription("This object indicates one of the determining factors affecting the 'scope of aggregation' for the statistics contained by the row. If the value of this column is 'all', then the 'scope of aggregation' may include all subscriber sessions, regardless of type. If the value of this column is not 'all', then the 'scope of aggregation' may include subscriber sessions of the indicated subscriber session type.")
_CsubAggStatsPendingSessions_Type = Gauge32
_CsubAggStatsPendingSessions_Object = MibTableColumn
csubAggStatsPendingSessions = _CsubAggStatsPendingSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 4),
    _CsubAggStatsPendingSessions_Type()
)
csubAggStatsPendingSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsPendingSessions.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsPendingSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    csubAggStatsPendingSessions.setDescription("This object indicates the current number of subscriber sessions within the 'scope of aggregation' that are in the PENDING state.")
_CsubAggStatsUpSessions_Type = Gauge32
_CsubAggStatsUpSessions_Object = MibTableColumn
csubAggStatsUpSessions = _CsubAggStatsUpSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 5),
    _CsubAggStatsUpSessions_Type()
)
csubAggStatsUpSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsUpSessions.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsUpSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    csubAggStatsUpSessions.setDescription("This object indicates the current number of subscriber sessions within the 'scope of aggregation' that are in the UP state.")
_CsubAggStatsAuthSessions_Type = Gauge32
_CsubAggStatsAuthSessions_Object = MibTableColumn
csubAggStatsAuthSessions = _CsubAggStatsAuthSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 6),
    _CsubAggStatsAuthSessions_Type()
)
csubAggStatsAuthSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsAuthSessions.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsAuthSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    csubAggStatsAuthSessions.setDescription("This object indicates the current number of subscriber session within the 'scope of aggregation' that have been authenticated.")
_CsubAggStatsUnAuthSessions_Type = Gauge32
_CsubAggStatsUnAuthSessions_Object = MibTableColumn
csubAggStatsUnAuthSessions = _CsubAggStatsUnAuthSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 7),
    _CsubAggStatsUnAuthSessions_Type()
)
csubAggStatsUnAuthSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsUnAuthSessions.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsUnAuthSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    csubAggStatsUnAuthSessions.setDescription("This object indicates the current number of subscriber session within the 'scope of aggregation' that have not been authenticated.")
_CsubAggStatsLightWeightSessions_Type = Gauge32
_CsubAggStatsLightWeightSessions_Object = MibTableColumn
csubAggStatsLightWeightSessions = _CsubAggStatsLightWeightSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 8),
    _CsubAggStatsLightWeightSessions_Type()
)
csubAggStatsLightWeightSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsLightWeightSessions.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsLightWeightSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    csubAggStatsLightWeightSessions.setDescription("This object indicates the current number of subscriber sessions within the 'scope of aggregation' that are less resource intensive.")
_CsubAggStatsRedSessions_Type = Gauge32
_CsubAggStatsRedSessions_Object = MibTableColumn
csubAggStatsRedSessions = _CsubAggStatsRedSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 9),
    _CsubAggStatsRedSessions_Type()
)
csubAggStatsRedSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsRedSessions.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsRedSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    csubAggStatsRedSessions.setDescription("This object indicates the current number of subscriber sessions within the 'scope of aggregation' that are redundant (i.e., sessions with a csubSessionRedundancyMode of 'standby').")
_CsubAggStatsHighUpSessions_Type = Gauge32
_CsubAggStatsHighUpSessions_Object = MibTableColumn
csubAggStatsHighUpSessions = _CsubAggStatsHighUpSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 10),
    _CsubAggStatsHighUpSessions_Type()
)
csubAggStatsHighUpSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsHighUpSessions.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsHighUpSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    csubAggStatsHighUpSessions.setDescription("This object indicates the highest number of subscriber sessions within the 'scope of aggregation' observed simultaneously in the UP state since the last discontinuity time.")
_CsubAggStatsAvgSessionUptime_Type = Gauge32
_CsubAggStatsAvgSessionUptime_Object = MibTableColumn
csubAggStatsAvgSessionUptime = _CsubAggStatsAvgSessionUptime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 11),
    _CsubAggStatsAvgSessionUptime_Type()
)
csubAggStatsAvgSessionUptime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsAvgSessionUptime.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsAvgSessionUptime.setUnits("seconds")
if mibBuilder.loadTexts:
    csubAggStatsAvgSessionUptime.setDescription("This object indicates the average time subscriber sessions within the 'scope of aggregation' spent in the UP state. The system calculates this average over all subscriber sessions maintained by all nodes contained by the 'scope of aggregation' since the last discontinuity time.")
_CsubAggStatsAvgSessionRPM_Type = Gauge32
_CsubAggStatsAvgSessionRPM_Object = MibTableColumn
csubAggStatsAvgSessionRPM = _CsubAggStatsAvgSessionRPM_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 12),
    _CsubAggStatsAvgSessionRPM_Type()
)
csubAggStatsAvgSessionRPM.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsAvgSessionRPM.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsAvgSessionRPM.setUnits("sessions per minute")
if mibBuilder.loadTexts:
    csubAggStatsAvgSessionRPM.setDescription("This object indicates the average rate (per minute) at which the nodes contained by the 'scope of aggregation' have established new subscriber sessions.")
_CsubAggStatsAvgSessionRPH_Type = Gauge32
_CsubAggStatsAvgSessionRPH_Object = MibTableColumn
csubAggStatsAvgSessionRPH = _CsubAggStatsAvgSessionRPH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 13),
    _CsubAggStatsAvgSessionRPH_Type()
)
csubAggStatsAvgSessionRPH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsAvgSessionRPH.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsAvgSessionRPH.setUnits("sessions per hour")
if mibBuilder.loadTexts:
    csubAggStatsAvgSessionRPH.setDescription("This object indicates the average rate (per hour) at which the nodes contained by the 'scope of aggregation' have established new subscriber sessions.")
_CsubAggStatsThrottleEngagements_Type = Counter64
_CsubAggStatsThrottleEngagements_Object = MibTableColumn
csubAggStatsThrottleEngagements = _CsubAggStatsThrottleEngagements_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 14),
    _CsubAggStatsThrottleEngagements_Type()
)
csubAggStatsThrottleEngagements.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsThrottleEngagements.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsThrottleEngagements.setUnits("engagements")
if mibBuilder.loadTexts:
    csubAggStatsThrottleEngagements.setDescription("This object indicates the number of times that nodes contained within the 'scope of aggregation' have engaged the subscriber session throttle since the last discontinuity time. The mechanics of a subscriber session throttle vary with subscriber session type and implementation. However, the general concept of the throttle prevents a node from having to deal with more than a configured number of requests to establish subscriber sessions from the same CPE within the a configured interval of time. When the number of requests exceeds the configured threshold within the configured interval, then the node processing the requests engages the throttle. Typically, when a node engages a throttle, it drops requests from the CPE for some period of time, after which the node disengages the throttle. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of csubAggStatsDiscontinuityTime.")
_CsubAggStatsTotalCreatedSessions_Type = Counter64
_CsubAggStatsTotalCreatedSessions_Object = MibTableColumn
csubAggStatsTotalCreatedSessions = _CsubAggStatsTotalCreatedSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 15),
    _CsubAggStatsTotalCreatedSessions_Type()
)
csubAggStatsTotalCreatedSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsTotalCreatedSessions.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsTotalCreatedSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    csubAggStatsTotalCreatedSessions.setDescription("This object indicates the total number of subscriber sessions within the 'scope of aggregation' created since the discontinuity time. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of csubAggStatsDiscontinuityTime.")
_CsubAggStatsTotalFailedSessions_Type = Counter64
_CsubAggStatsTotalFailedSessions_Object = MibTableColumn
csubAggStatsTotalFailedSessions = _CsubAggStatsTotalFailedSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 16),
    _CsubAggStatsTotalFailedSessions_Type()
)
csubAggStatsTotalFailedSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsTotalFailedSessions.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsTotalFailedSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    csubAggStatsTotalFailedSessions.setDescription("This object indicates the total number of subscriber sessions within the 'scope of aggregation' that were in the PENDING state and terminated for reasons other than disconnect since the last discontinuity time. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of csubAggStatsDiscontinuityTime.")
_CsubAggStatsTotalUpSessions_Type = Counter64
_CsubAggStatsTotalUpSessions_Object = MibTableColumn
csubAggStatsTotalUpSessions = _CsubAggStatsTotalUpSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 17),
    _CsubAggStatsTotalUpSessions_Type()
)
csubAggStatsTotalUpSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsTotalUpSessions.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsTotalUpSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    csubAggStatsTotalUpSessions.setDescription("This object indicates the total number of subscriber sessions within the 'scope of aggregation' that transitioned to the UP state since the last discontinuity time. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of csubAggStatsDiscontinuityTime")
_CsubAggStatsTotalAuthSessions_Type = Counter64
_CsubAggStatsTotalAuthSessions_Object = MibTableColumn
csubAggStatsTotalAuthSessions = _CsubAggStatsTotalAuthSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 18),
    _CsubAggStatsTotalAuthSessions_Type()
)
csubAggStatsTotalAuthSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsTotalAuthSessions.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsTotalAuthSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    csubAggStatsTotalAuthSessions.setDescription("This object indicates the total number of subscriber sessions within the 'scope of aggregation' that transitioned from the UNAUTHENTICATED to the AUTHENTICATED state since the last discontinuity time. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of csubAggStatsDiscontinuityTime")
_CsubAggStatsTotalDiscSessions_Type = Counter64
_CsubAggStatsTotalDiscSessions_Object = MibTableColumn
csubAggStatsTotalDiscSessions = _CsubAggStatsTotalDiscSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 19),
    _CsubAggStatsTotalDiscSessions_Type()
)
csubAggStatsTotalDiscSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsTotalDiscSessions.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsTotalDiscSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    csubAggStatsTotalDiscSessions.setDescription("This object indicates the total number of subscriber sessions terminated due to a disconnect event since the last discontinuity time. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of csubAggStatsDiscontinuityTime")
_CsubAggStatsTotalLightWeightSessions_Type = Counter64
_CsubAggStatsTotalLightWeightSessions_Object = MibTableColumn
csubAggStatsTotalLightWeightSessions = _CsubAggStatsTotalLightWeightSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 20),
    _CsubAggStatsTotalLightWeightSessions_Type()
)
csubAggStatsTotalLightWeightSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsTotalLightWeightSessions.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsTotalLightWeightSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    csubAggStatsTotalLightWeightSessions.setDescription("This object indicates the total number of subscriber sessions that are less resource intensive")
_CsubAggStatsTotalFlowsUp_Type = Counter64
_CsubAggStatsTotalFlowsUp_Object = MibTableColumn
csubAggStatsTotalFlowsUp = _CsubAggStatsTotalFlowsUp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 21),
    _CsubAggStatsTotalFlowsUp_Type()
)
csubAggStatsTotalFlowsUp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsTotalFlowsUp.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsTotalFlowsUp.setUnits("sessions")
if mibBuilder.loadTexts:
    csubAggStatsTotalFlowsUp.setDescription("This object indicates the total number of differential traffic classes on subscriber sessions. IP ACLs are used to create differential flows(Traffic Classes). Each Traffic Class can have a different set of features applied.")
_CsubAggStatsDayCreatedSessions_Type = PerfTotalCount
_CsubAggStatsDayCreatedSessions_Object = MibTableColumn
csubAggStatsDayCreatedSessions = _CsubAggStatsDayCreatedSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 22),
    _CsubAggStatsDayCreatedSessions_Type()
)
csubAggStatsDayCreatedSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsDayCreatedSessions.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsDayCreatedSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    csubAggStatsDayCreatedSessions.setDescription("This object indicates the total number of subscriber sessions within the 'scope of aggregation' created during the last 24 hours. The system calculates the value of this column by summing the values of all instances of csubAggStatsIntCreatedSessions that expand this row and have a corresponding csubAggStatsIntValid of 'true'.")
_CsubAggStatsDayFailedSessions_Type = PerfTotalCount
_CsubAggStatsDayFailedSessions_Object = MibTableColumn
csubAggStatsDayFailedSessions = _CsubAggStatsDayFailedSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 23),
    _CsubAggStatsDayFailedSessions_Type()
)
csubAggStatsDayFailedSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsDayFailedSessions.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsDayFailedSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    csubAggStatsDayFailedSessions.setDescription("This object indicates the total number of subscriber sessions within the 'scope of aggregation' that were in the PENDING state and terminated for reasons other than disconnect during the last 24 hours. The system calculates the value of this column by summing the values of all instances of csubAggStatsIntFailedSessions that expand this row and have a corresponding csubAggStatsIntValid of 'true'.")
_CsubAggStatsDayUpSessions_Type = PerfTotalCount
_CsubAggStatsDayUpSessions_Object = MibTableColumn
csubAggStatsDayUpSessions = _CsubAggStatsDayUpSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 24),
    _CsubAggStatsDayUpSessions_Type()
)
csubAggStatsDayUpSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsDayUpSessions.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsDayUpSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    csubAggStatsDayUpSessions.setDescription("This object indicates the total number of subscriber sessions within the 'scope of aggregation' that transitioned to the UP state during the last 24 hours. The system calculates the value of this column by summing the values of all instances of csubAggStatsIntUpSessions that expand this row and have a corresponding csubAggStatsIntValid of 'true'.")
_CsubAggStatsDayAuthSessions_Type = PerfTotalCount
_CsubAggStatsDayAuthSessions_Object = MibTableColumn
csubAggStatsDayAuthSessions = _CsubAggStatsDayAuthSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 25),
    _CsubAggStatsDayAuthSessions_Type()
)
csubAggStatsDayAuthSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsDayAuthSessions.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsDayAuthSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    csubAggStatsDayAuthSessions.setDescription("This object indicates the total number of subscriber sessions within the 'scope of aggregation' that transitioned from the UNAUTHENTICATED to the AUTHENTICATED state during the last 24 hours. The system calculates the value of this column by summing the values of all instances of csubAggStatsIntAuthSessions that expand this row and have a corresponding csubAggStatsIntValid of 'true'.")
_CsubAggStatsDayDiscSessions_Type = PerfTotalCount
_CsubAggStatsDayDiscSessions_Object = MibTableColumn
csubAggStatsDayDiscSessions = _CsubAggStatsDayDiscSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 26),
    _CsubAggStatsDayDiscSessions_Type()
)
csubAggStatsDayDiscSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsDayDiscSessions.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsDayDiscSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    csubAggStatsDayDiscSessions.setDescription("This object indicates the total number of subscriber sessions terminated due to a disconnect event during the last 24 hours. The system calculates the value of this column by summing the values of all instances of csubAggStatsIntDiscSessions that expand this row and have a corresponding csubAggStatsIntValid of 'true'.")


class _CsubAggStatsCurrTimeElapsed_Type(Gauge32):
    """Custom type csubAggStatsCurrTimeElapsed based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 899),
    )


_CsubAggStatsCurrTimeElapsed_Type.__name__ = "Gauge32"
_CsubAggStatsCurrTimeElapsed_Object = MibTableColumn
csubAggStatsCurrTimeElapsed = _CsubAggStatsCurrTimeElapsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 27),
    _CsubAggStatsCurrTimeElapsed_Type()
)
csubAggStatsCurrTimeElapsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsCurrTimeElapsed.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsCurrTimeElapsed.setUnits("seconds")
if mibBuilder.loadTexts:
    csubAggStatsCurrTimeElapsed.setDescription("This object indicates the time that has elapsed since the beginning of the current 15-minute measurement interval. If, for some reason, such as an adjustment in the system's time-of-day clock, the current interval exceeds the maximum value, then the value of this column will be the maximum value.")


class _CsubAggStatsCurrValidIntervals_Type(Gauge32):
    """Custom type csubAggStatsCurrValidIntervals based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_CsubAggStatsCurrValidIntervals_Type.__name__ = "Gauge32"
_CsubAggStatsCurrValidIntervals_Object = MibTableColumn
csubAggStatsCurrValidIntervals = _CsubAggStatsCurrValidIntervals_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 28),
    _CsubAggStatsCurrValidIntervals_Type()
)
csubAggStatsCurrValidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsCurrValidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsCurrValidIntervals.setUnits("intervals")
if mibBuilder.loadTexts:
    csubAggStatsCurrValidIntervals.setDescription("This object indicates the number of intervals for which data was collected. The value of this column will be '96' unless the measurement was started (or restarted) within 1,440 minutes, in which case the value will be the number of complete 15-minute intervals for which the system has at least some data. In certain cases it is possible that some intervals are unavailable, in which case the value of this column will be maximum interval number for which data is available.")


class _CsubAggStatsCurrInvalidIntervals_Type(Gauge32):
    """Custom type csubAggStatsCurrInvalidIntervals based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_CsubAggStatsCurrInvalidIntervals_Type.__name__ = "Gauge32"
_CsubAggStatsCurrInvalidIntervals_Object = MibTableColumn
csubAggStatsCurrInvalidIntervals = _CsubAggStatsCurrInvalidIntervals_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 29),
    _CsubAggStatsCurrInvalidIntervals_Type()
)
csubAggStatsCurrInvalidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsCurrInvalidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsCurrInvalidIntervals.setUnits("intervals")
if mibBuilder.loadTexts:
    csubAggStatsCurrInvalidIntervals.setDescription("This object indicates the number of intervals in the range from 0 to csubCurrValidIntervals for which no data is available. This object will typically be '0' except in certain circumstances when some intervals are unavailable.")


class _CsubAggStatsCurrFlowsUp_Type(Gauge32):
    """Custom type csubAggStatsCurrFlowsUp based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_CsubAggStatsCurrFlowsUp_Type.__name__ = "Gauge32"
_CsubAggStatsCurrFlowsUp_Object = MibTableColumn
csubAggStatsCurrFlowsUp = _CsubAggStatsCurrFlowsUp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 30),
    _CsubAggStatsCurrFlowsUp_Type()
)
csubAggStatsCurrFlowsUp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsCurrFlowsUp.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsCurrFlowsUp.setUnits("intervals")
if mibBuilder.loadTexts:
    csubAggStatsCurrFlowsUp.setDescription("This object indicates the current number of differential traffic classes on subscriber sessions currently UP. IP ACLs are used to create differential flows (Traffic Classes).Each Traffic Class can have a different set of features applied.")
_CsubAggStatsCurrCreatedSessions_Type = PerfCurrentCount
_CsubAggStatsCurrCreatedSessions_Object = MibTableColumn
csubAggStatsCurrCreatedSessions = _CsubAggStatsCurrCreatedSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 31),
    _CsubAggStatsCurrCreatedSessions_Type()
)
csubAggStatsCurrCreatedSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsCurrCreatedSessions.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsCurrCreatedSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    csubAggStatsCurrCreatedSessions.setDescription("This object indicates the total number of subscriber sessions within the 'scope of aggregation' created during the current 15-minute interval.")
_CsubAggStatsCurrFailedSessions_Type = PerfCurrentCount
_CsubAggStatsCurrFailedSessions_Object = MibTableColumn
csubAggStatsCurrFailedSessions = _CsubAggStatsCurrFailedSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 32),
    _CsubAggStatsCurrFailedSessions_Type()
)
csubAggStatsCurrFailedSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsCurrFailedSessions.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsCurrFailedSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    csubAggStatsCurrFailedSessions.setDescription("This object indicates the total number of subscriber sessions within the 'scope of aggregation' that were in the PENDING state and terminated for reasons other than disconnect during the current 15-minute interval.")
_CsubAggStatsCurrUpSessions_Type = PerfCurrentCount
_CsubAggStatsCurrUpSessions_Object = MibTableColumn
csubAggStatsCurrUpSessions = _CsubAggStatsCurrUpSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 33),
    _CsubAggStatsCurrUpSessions_Type()
)
csubAggStatsCurrUpSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsCurrUpSessions.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsCurrUpSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    csubAggStatsCurrUpSessions.setDescription("This object indicates the total number of subscriber sessions within the 'scope of aggregation' that transitioned to the UP state during the current 15-minute interval.")
_CsubAggStatsCurrAuthSessions_Type = PerfCurrentCount
_CsubAggStatsCurrAuthSessions_Object = MibTableColumn
csubAggStatsCurrAuthSessions = _CsubAggStatsCurrAuthSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 34),
    _CsubAggStatsCurrAuthSessions_Type()
)
csubAggStatsCurrAuthSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsCurrAuthSessions.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsCurrAuthSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    csubAggStatsCurrAuthSessions.setDescription("This object indicates the total number of subscriber sessions within the 'scope of aggregation' that transitioned from the UNAUTHENTICATED to the AUTHENTICATED state during the current 15-minute interval.")
_CsubAggStatsCurrDiscSessions_Type = PerfCurrentCount
_CsubAggStatsCurrDiscSessions_Object = MibTableColumn
csubAggStatsCurrDiscSessions = _CsubAggStatsCurrDiscSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 35),
    _CsubAggStatsCurrDiscSessions_Type()
)
csubAggStatsCurrDiscSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsCurrDiscSessions.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsCurrDiscSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    csubAggStatsCurrDiscSessions.setDescription("This object indicates the total number of subscriber sessions terminated due to a disconnect event during the current 15-minute interval.")
_CsubAggStatsDiscontinuityTime_Type = DateAndTime
_CsubAggStatsDiscontinuityTime_Object = MibTableColumn
csubAggStatsDiscontinuityTime = _CsubAggStatsDiscontinuityTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 1, 1, 36),
    _CsubAggStatsDiscontinuityTime_Type()
)
csubAggStatsDiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsDiscontinuityTime.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsDiscontinuityTime.setDescription("The date and time (as determined by the system's clock) of the most recent occurrence of an event affecting the continuity of the aggregation statistics for this aggregation point.")
_CsubAggStatsIntTable_Object = MibTable
csubAggStatsIntTable = _CsubAggStatsIntTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 2)
)
if mibBuilder.loadTexts:
    csubAggStatsIntTable.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsIntTable.setDescription("This table contains aggregated subscriber session performance data collected for as much as a day's worth of 15-minute measurement intervals. This table has an expansion dependent relationship on the csubAggStatsTable, containing zero or more rows for each row contained by the csubAggStatsTable. Observe that the collection and maintenance of aggregated subscriber performance data is OPTIONAL for all scopes of aggregation. However, an implementation should maintain at least one interval for the 'scope of aggregation' that contains all subscriber sessions maintained by the system.")
_CsubAggStatsIntEntry_Object = MibTableRow
csubAggStatsIntEntry = _CsubAggStatsIntEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 2, 1)
)
csubAggStatsIntEntry.setIndexNames(
    (0, "CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsPointType"),
    (0, "CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsPoint"),
    (0, "CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsSessionType"),
    (0, "CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsIntNumber"),
)
if mibBuilder.loadTexts:
    csubAggStatsIntEntry.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsIntEntry.setDescription("An entry contains the aggregated subscriber session performance data collected over a single 15-minute measurement interval within a 'scope of aggregation'. For further details regarding 'scope of aggregation', see the descriptive text associated with the csubAggStatsEntry.")


class _CsubAggStatsIntNumber_Type(Unsigned32):
    """Custom type csubAggStatsIntNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_CsubAggStatsIntNumber_Type.__name__ = "Unsigned32"
_CsubAggStatsIntNumber_Object = MibTableColumn
csubAggStatsIntNumber = _CsubAggStatsIntNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 2, 1, 1),
    _CsubAggStatsIntNumber_Type()
)
csubAggStatsIntNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csubAggStatsIntNumber.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsIntNumber.setDescription("This object indicates the interval number identifying the 15-minute measurement interval for which aggregated subscriber session performance data was successfully collected by the system. The interval identified by the value '1' represents the most recent 15-minute measurement interval, and the interval identified by the value (n) represents the interval immediately preceding the interval identified by the value (n-1).")
_CsubAggStatsIntValid_Type = TruthValue
_CsubAggStatsIntValid_Object = MibTableColumn
csubAggStatsIntValid = _CsubAggStatsIntValid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 2, 1, 2),
    _CsubAggStatsIntValid_Type()
)
csubAggStatsIntValid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsIntValid.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsIntValid.setDescription("This object indicates whether the data for the 15-minute measurement interval is valid.")
_CsubAggStatsIntCreatedSessions_Type = PerfIntervalCount
_CsubAggStatsIntCreatedSessions_Object = MibTableColumn
csubAggStatsIntCreatedSessions = _CsubAggStatsIntCreatedSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 2, 1, 3),
    _CsubAggStatsIntCreatedSessions_Type()
)
csubAggStatsIntCreatedSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsIntCreatedSessions.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsIntCreatedSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    csubAggStatsIntCreatedSessions.setDescription("This object indicates the total number of subscriber sessions within the 'scope of aggregation' created during the 15-minute measurement interval.")
_CsubAggStatsIntFailedSessions_Type = PerfIntervalCount
_CsubAggStatsIntFailedSessions_Object = MibTableColumn
csubAggStatsIntFailedSessions = _CsubAggStatsIntFailedSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 2, 1, 4),
    _CsubAggStatsIntFailedSessions_Type()
)
csubAggStatsIntFailedSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsIntFailedSessions.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsIntFailedSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    csubAggStatsIntFailedSessions.setDescription("This object indicates the total number of subscriber sessions within the 'scope of aggregation' that were in the PENDING state and terminated for reasons other than disconnect during the 15-minute measurement interval.")
_CsubAggStatsIntUpSessions_Type = PerfIntervalCount
_CsubAggStatsIntUpSessions_Object = MibTableColumn
csubAggStatsIntUpSessions = _CsubAggStatsIntUpSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 2, 1, 5),
    _CsubAggStatsIntUpSessions_Type()
)
csubAggStatsIntUpSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsIntUpSessions.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsIntUpSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    csubAggStatsIntUpSessions.setDescription("This object indicates the total number of subscriber sessions within the 'scope of aggregation' that transitioned to the UP state during the 15-minute measurement interval.")
_CsubAggStatsIntAuthSessions_Type = PerfIntervalCount
_CsubAggStatsIntAuthSessions_Object = MibTableColumn
csubAggStatsIntAuthSessions = _CsubAggStatsIntAuthSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 2, 1, 6),
    _CsubAggStatsIntAuthSessions_Type()
)
csubAggStatsIntAuthSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsIntAuthSessions.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsIntAuthSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    csubAggStatsIntAuthSessions.setDescription("This object indicates the total number of subscriber sessions within the 'scope of aggregation' that transitioned from the UNAUTHENTICATED to the AUTHENTICATED state during the 15-minute measurement interval.")
_CsubAggStatsIntDiscSessions_Type = PerfIntervalCount
_CsubAggStatsIntDiscSessions_Object = MibTableColumn
csubAggStatsIntDiscSessions = _CsubAggStatsIntDiscSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 2, 1, 7),
    _CsubAggStatsIntDiscSessions_Type()
)
csubAggStatsIntDiscSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubAggStatsIntDiscSessions.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsIntDiscSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    csubAggStatsIntDiscSessions.setDescription("This object indicates the total number of subscriber sessions terminated due to a disconnect event during the 15-minute measurement interval.")
_CsubAggStatsThreshTable_Object = MibTable
csubAggStatsThreshTable = _CsubAggStatsThreshTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 3)
)
if mibBuilder.loadTexts:
    csubAggStatsThreshTable.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsThreshTable.setDescription("Please enter the Table Description here.")
_CsubAggStatsThreshEntry_Object = MibTableRow
csubAggStatsThreshEntry = _CsubAggStatsThreshEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 3, 1)
)
csubAggStatsThreshEntry.setIndexNames(
    (0, "CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionRisingThresh"),
)
if mibBuilder.loadTexts:
    csubAggStatsThreshEntry.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsThreshEntry.setDescription("A row in this table exists for each row in the csubAggStatsTable. Each row defines the set of thresholds and evaluation attributes for an aggregation point.")


class _CsubSessionRisingThresh_Type(Unsigned32):
    """Custom type csubSessionRisingThresh based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CsubSessionRisingThresh_Type.__name__ = "Unsigned32"
_CsubSessionRisingThresh_Object = MibTableColumn
csubSessionRisingThresh = _CsubSessionRisingThresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 3, 1, 1),
    _CsubSessionRisingThresh_Type()
)
csubSessionRisingThresh.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csubSessionRisingThresh.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionRisingThresh.setDescription("This threshold, if non-zero, indicates the rising threshold for the value of csubAggStatsUpSessions for the aggregation point, When the current sample of csubAggStatsUpSessions is greater than or equal to this threshold, and the value of csubAggStatsUpSessions for the last sample interval was less than this thershold, the csubSessionRisingNotif is triggered. If the value of this threshold is 0, the threshold is not evaluated.")


class _CsubSessionFallingThresh_Type(Unsigned32):
    """Custom type csubSessionFallingThresh based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CsubSessionFallingThresh_Type.__name__ = "Unsigned32"
_CsubSessionFallingThresh_Object = MibTableColumn
csubSessionFallingThresh = _CsubSessionFallingThresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 3, 1, 2),
    _CsubSessionFallingThresh_Type()
)
csubSessionFallingThresh.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csubSessionFallingThresh.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionFallingThresh.setDescription("This threshold, if non-zero, indicates the falling threshold for the value of csubAggStatsUpSessions for the aggregation point, When the current sample of csubAggStatsUpSessions is less than or equal to this threshold, and the value of csubAggStatsUpSessions for the last sample interval was greater than this thershold, the csubSessionFallingNotif is triggered. If the value of this threshold is 0, the threshold is not evaluated.")


class _CsubSessionDeltaPercentFallingThresh_Type(Unsigned32):
    """Custom type csubSessionDeltaPercentFallingThresh based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CsubSessionDeltaPercentFallingThresh_Type.__name__ = "Unsigned32"
_CsubSessionDeltaPercentFallingThresh_Object = MibTableColumn
csubSessionDeltaPercentFallingThresh = _CsubSessionDeltaPercentFallingThresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 3, 1, 3),
    _CsubSessionDeltaPercentFallingThresh_Type()
)
csubSessionDeltaPercentFallingThresh.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csubSessionDeltaPercentFallingThresh.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionDeltaPercentFallingThresh.setDescription("This threshold, if non-zero, indicates the delta falling threshold as a percentage of the value of csubAggStatsUpSessions for the aggregation point, The delta as a percentage of csubAggStatsUpSessions (delta_percent) is calculated as follows: current value of csubAggStatsUpSessions = value(n) previous sampled value of csubAggStatsUpSessions = value(n-1) delta_percent = ((value(n-1) - value(n)) / value(n-1)) * 100 If the delta_percent value of the current evaluation interval is greater than the value of this threshold, a csubSessionDeltaPercentLossNotif is triggered. If the value of this threshold is 0, the threshold is not evaluated.")


class _CsubSessionThreshEvalInterval_Type(Unsigned32):
    """Custom type csubSessionThreshEvalInterval based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 900),
    )


_CsubSessionThreshEvalInterval_Type.__name__ = "Unsigned32"
_CsubSessionThreshEvalInterval_Object = MibTableColumn
csubSessionThreshEvalInterval = _CsubSessionThreshEvalInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 2, 3, 1, 4),
    _CsubSessionThreshEvalInterval_Type()
)
csubSessionThreshEvalInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csubSessionThreshEvalInterval.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionThreshEvalInterval.setDescription("The value of this object sets the number of seconds between samples for threshold evaluation. For implementations capable of per-session event evaluation of thresholds this object represents the maximum number of seconds between samples.")
_CsubJob_ObjectIdentity = ObjectIdentity
csubJob = _CsubJob_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3)
)


class _CsubJobFinishedNotifyEnable_Type(TruthValue):
    """Custom type csubJobFinishedNotifyEnable based on TruthValue"""
    defaultValue = 1


_CsubJobFinishedNotifyEnable_Type.__name__ = "TruthValue"
_CsubJobFinishedNotifyEnable_Object = MibScalar
csubJobFinishedNotifyEnable = _CsubJobFinishedNotifyEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 1),
    _CsubJobFinishedNotifyEnable_Type()
)
csubJobFinishedNotifyEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csubJobFinishedNotifyEnable.setStatus("current")
if mibBuilder.loadTexts:
    csubJobFinishedNotifyEnable.setDescription("This object specifies whether the system generates a csubJobFinishedNotify notification when the system finishes processing a subscriber session job.")
_CsubJobIndexedAttributes_Type = SubSessionIdentities
_CsubJobIndexedAttributes_Object = MibScalar
csubJobIndexedAttributes = _CsubJobIndexedAttributes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 2),
    _CsubJobIndexedAttributes_Type()
)
csubJobIndexedAttributes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubJobIndexedAttributes.setStatus("current")
if mibBuilder.loadTexts:
    csubJobIndexedAttributes.setDescription("This object indicates which subscriber session identities the system maintains as searchable keys. This value serves the EMS/NMS in configuring a subscriber session query, as at least one match criteria must be an 'indexed attribute'.")
_CsubJobIdNext_Type = SubscriberJobIdentifierOrZero
_CsubJobIdNext_Object = MibScalar
csubJobIdNext = _CsubJobIdNext_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 3),
    _CsubJobIdNext_Type()
)
csubJobIdNext.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubJobIdNext.setStatus("current")
if mibBuilder.loadTexts:
    csubJobIdNext.setDescription("This object indicates the next available identifier for the creation of a new row in the csubJobTable. If no available identifier exists, then this object has the value '0'.")


class _CsubJobMaxNumber_Type(Unsigned32):
    """Custom type csubJobMaxNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CsubJobMaxNumber_Type.__name__ = "Unsigned32"
_CsubJobMaxNumber_Object = MibScalar
csubJobMaxNumber = _CsubJobMaxNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 4),
    _CsubJobMaxNumber_Type()
)
csubJobMaxNumber.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csubJobMaxNumber.setStatus("current")
if mibBuilder.loadTexts:
    csubJobMaxNumber.setUnits("jobs")
if mibBuilder.loadTexts:
    csubJobMaxNumber.setDescription("This object indicates the maximum number of outstanding subscriber session jobs the system can support. If the csubJobTable contains a number of rows (i.e., the value of csubJobCount) equal to this value, then any attempt to create a new row will result in a response with an error-status of 'resourceUnavailable'.")


class _CsubJobMaxLife_Type(Unsigned32):
    """Custom type csubJobMaxLife based on Unsigned32"""
    defaultValue = 300

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CsubJobMaxLife_Type.__name__ = "Unsigned32"
_CsubJobMaxLife_Object = MibScalar
csubJobMaxLife = _CsubJobMaxLife_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 5),
    _CsubJobMaxLife_Type()
)
csubJobMaxLife.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csubJobMaxLife.setStatus("current")
if mibBuilder.loadTexts:
    csubJobMaxLife.setUnits("seconds")
if mibBuilder.loadTexts:
    csubJobMaxLife.setDescription("This object specifies the maximum life a subscriber session report corresponding to a subscriber session job having a csubJobType of 'query'. The system tracks the time elapsed after it finishes processing a query. When the time elapsed reaches the value specified by this column, the system automatically destroys the report. A value of '0' disables the automatic destruction of reports.")
_CsubJobCount_Type = Gauge32
_CsubJobCount_Object = MibScalar
csubJobCount = _CsubJobCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 6),
    _CsubJobCount_Type()
)
csubJobCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubJobCount.setStatus("current")
if mibBuilder.loadTexts:
    csubJobCount.setUnits("jobs")
if mibBuilder.loadTexts:
    csubJobCount.setDescription("This object indicates the number of subscriber session jobs currently maintained by the csubJobTable.")
_CsubJobTable_Object = MibTable
csubJobTable = _CsubJobTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 7)
)
if mibBuilder.loadTexts:
    csubJobTable.setStatus("current")
if mibBuilder.loadTexts:
    csubJobTable.setDescription("This table contains the subscriber session jobs submitted by the EMS/NMS.")
_CsubJobEntry_Object = MibTableRow
csubJobEntry = _CsubJobEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 7, 1)
)
csubJobEntry.setIndexNames(
    (0, "CISCO-SUBSCRIBER-SESSION-MIB", "csubJobId"),
)
if mibBuilder.loadTexts:
    csubJobEntry.setStatus("current")
if mibBuilder.loadTexts:
    csubJobEntry.setDescription("An entry describing a subscriber session job. At this time, subscriber session jobs can perform one of two tasks: - Subscriber Session Query This type of job invokes the report generator, which builds a list of subscriber sessions matching criteria specified by the corresponding row in the csubJobMatchParamsTable. The list built by the report generator must conform to parameters specified by the corresponding row in csubJobQueryParamsTable, which at this time only affects sorting order. - Subscriber Session Clear This type of job causes the system to terminate those subscriber sessions matching criteria specified by the corresponding row in the csubJobMatchParamsTable. The following procedure summarizes how the EMS/NMS can start and monitor a subscriber session job: 1) The EMS/NMS must start by reading csubJobIdNext. If it is zero, continue polling csubJobIdNext until it is non-zero. 2) The EMS/NMS creates a row in the csubJobTable using the instance identifier retrieved in the last step. Since every object contained by the entry with a MAX-ACCESS of 'read-create' specifies a default value, it makes little difference whether the EMS/NMS employs create-and-wait or create-and-go semantics. 3) The EMS/NMS sets the type of subscriber session job by setting the corresponding instance of csubJobType. 4a) If the job is a 'query', then the EMS/NMS must configure the query before starting it by setting columns contained by the corresponding rows in the csubJobMatchParamsTable and csubJobQueryParamsTable. 4b) If job is a 'clear', then the EMS/NMS must configure the job before starting it by setting columns contained by the corresponding row in the csubJobMatchParamsTable. 5) The EMS/NMS can now start the job by setting the corresponding instance of csubJobControl to 'start'. 6) The EMS/NMS can monitor the progress of the job by polling the corresponding instance of csubJobState. It can also wait for a csubJobFinishedNotify notification. When the state of the job transitions to 'finished', then the system has finished executing the job. 7) The EMS/NMS can determine the final status of the job by reading the corresponding instance of csubJobFinishedReason. If job is a 'query' and the corresponding instance of csubJobFinishedReason is 'normal', then the EMS/NMS can safely read the report by retrieving the corresponding rows from the csubJobReportTable. 8a) After a job has finished, the EMS/NMS has the option of destroying it. It can do this by simply setting the corresponding instance of csubJobStatus to 'destroy'. Alternatively, the EMS/NMS may retain the job and execute it again in the future (by returning to step 5). Additionally, nothing would prevent the EMS/NMS from changing the job's type, which causes the automatic destruction of the corresponding report. 8b) If the job is a 'query' and the EMS/NMS opts to retain the job, then it may consider releasing the corresponding report after reading it. It can do this by setting the corresponding instance of csubJobControl to 'release'.")
_CsubJobId_Type = SubscriberJobIdentifier
_CsubJobId_Object = MibTableColumn
csubJobId = _CsubJobId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 7, 1, 1),
    _CsubJobId_Type()
)
csubJobId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csubJobId.setStatus("current")
if mibBuilder.loadTexts:
    csubJobId.setDescription("This object indicates an arbitrary, positive integer-value uniquely identifying the subscriber session job.")
_CsubJobStatus_Type = RowStatus
_CsubJobStatus_Object = MibTableColumn
csubJobStatus = _CsubJobStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 7, 1, 2),
    _CsubJobStatus_Type()
)
csubJobStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobStatus.setStatus("current")
if mibBuilder.loadTexts:
    csubJobStatus.setDescription("This object specifies the status of the subscriber session job. The following columns must be valid before activating a subscriber session job: - csubJobStorage - csubJobType - csubJobControl However, these objects specify a default value. Thus, it is possible to use create-and-go semantics without setting any additional columns. An implementation must allow the EMS/NMS to modify any column when this column is 'active', including columns defined in tables that have a one-to-one or sparse dependent relationship on this table.")


class _CsubJobStorage_Type(StorageType):
    """Custom type csubJobStorage based on StorageType"""
    defaultValue = 2


_CsubJobStorage_Type.__name__ = "StorageType"
_CsubJobStorage_Object = MibTableColumn
csubJobStorage = _CsubJobStorage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 7, 1, 3),
    _CsubJobStorage_Type()
)
csubJobStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobStorage.setStatus("current")
if mibBuilder.loadTexts:
    csubJobStorage.setDescription("This object specifies what happens to the subscriber session job upon restart.")


class _CsubJobType_Type(Integer32):
    """Custom type csubJobType based on Integer32"""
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
        *(("noop", 1),
          ("query", 2),
          ("clear", 3))
    )


_CsubJobType_Type.__name__ = "Integer32"
_CsubJobType_Object = MibTableColumn
csubJobType = _CsubJobType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 7, 1, 4),
    _CsubJobType_Type()
)
csubJobType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobType.setStatus("current")
if mibBuilder.loadTexts:
    csubJobType.setDescription("This object specifies the type of subscriber session job: 'noop' This type of job does nothing and simply serves as a convenient default value for newly created jobs, thereby allowing create-and-go row creation without having to specify the type of job. 'query' This type of job starts a subscriber session query. The system searches for any subscriber sessions matching the configured criteria and sorts them into a resulting report. Upon activation of a subscriber session with this value, the system automatically creates corresponding rows in the csubJobMatchParamsTable and csubQueryParamsTable. 'clear' This type of job causes the system to terminated all subscriber sessions matching configured criteria. Upon activation of a subscriber session with this value, the system automatically creates a corresponding row in the csubJobMatchParamsTable.")


class _CsubJobControl_Type(Integer32):
    """Custom type csubJobControl based on Integer32"""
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
        *(("noop", 1),
          ("start", 2),
          ("abort", 3),
          ("release", 4))
    )


_CsubJobControl_Type.__name__ = "Integer32"
_CsubJobControl_Object = MibTableColumn
csubJobControl = _CsubJobControl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 7, 1, 5),
    _CsubJobControl_Type()
)
csubJobControl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobControl.setStatus("current")
if mibBuilder.loadTexts:
    csubJobControl.setDescription("This object specifies an action relating to the subscriber session job: 'noop' This action does nothing. 'start' If the corresponding instance of csubJobType is 'noop', then this action simply causes the system to set the corresponding instances of csubJobState and csubJobFinishedReason to 'finished' and 'normal', respectively. If the corresponding instance of csubJobType is not 'noop' and the system is not executing a subscriber session job, then this action causes the system immediately execute the subscriber session job. If the corresponding instance of csubJobType is not 'noop' and the system is already executing a subscriber session job, then this action causes the system to put the job on the subscriber session job queue. 'abort' If the subscriber session job is in the subscriber session job queue, then this action causes the system to remove the job from the queue. If the system is executing the subscriber session job, then this action causes the system to stop the job. 'release' This action causes the system to destroy any corresponding rows in the csubJobReportTable. The system only accepts this action for a previously executed subscriber session job having a corresponding instance of csubJobType set to 'query'. Any attempt to issue this action under other circumstances will result in a response indicating an error-status of 'inconsistentValue'. When read, this column is always 'noop'.")


class _CsubJobState_Type(Integer32):
    """Custom type csubJobState based on Integer32"""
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
        *(("idle", 1),
          ("pending", 2),
          ("inProgress", 3),
          ("finished", 4))
    )


_CsubJobState_Type.__name__ = "Integer32"
_CsubJobState_Object = MibTableColumn
csubJobState = _CsubJobState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 7, 1, 6),
    _CsubJobState_Type()
)
csubJobState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubJobState.setStatus("current")
if mibBuilder.loadTexts:
    csubJobState.setDescription("This object indicates the current state of the subscriber session job: 'idle' This state indicates that the system has not executed the subscriber session job since it was created. 'pending' This state indicates that the subscriber session job is waiting in the subscriber session job queue. 'inProgress' This state indicates that the system is executing the subscriber session job. Observe that the system may execute more than one subscriber session job at a time. 'finished' This state indicates that the system has executed the subscriber session job and it has finished. The corresponding instance of csubJobFinishedReason indicates further details regarding the reason why the job finished.")
_CsubJobStartedTime_Type = TimeStamp
_CsubJobStartedTime_Object = MibTableColumn
csubJobStartedTime = _CsubJobStartedTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 7, 1, 7),
    _CsubJobStartedTime_Type()
)
csubJobStartedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubJobStartedTime.setStatus("current")
if mibBuilder.loadTexts:
    csubJobStartedTime.setDescription("This object indicates the value of sysUpTime when the system started executing the subscriber session job. This value will be '0' when the corresponding instance of csubJobState is 'idle' or 'pending'.")
_CsubJobFinishedTime_Type = TimeStamp
_CsubJobFinishedTime_Object = MibTableColumn
csubJobFinishedTime = _CsubJobFinishedTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 7, 1, 8),
    _CsubJobFinishedTime_Type()
)
csubJobFinishedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubJobFinishedTime.setStatus("current")
if mibBuilder.loadTexts:
    csubJobFinishedTime.setDescription("This object indicates the value of sysUpTime when the system finished executing the subscriber session job, for whatever reason. This value will be '0' when the corresponding instance of csubJobState is 'idle', 'pending', or 'inProgress'.")


class _CsubJobFinishedReason_Type(Integer32):
    """Custom type csubJobFinishedReason based on Integer32"""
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
        *(("invalid", 1),
          ("other", 2),
          ("normal", 3),
          ("aborted", 4),
          ("insufficientResources", 5),
          ("error", 6))
    )


_CsubJobFinishedReason_Type.__name__ = "Integer32"
_CsubJobFinishedReason_Object = MibTableColumn
csubJobFinishedReason = _CsubJobFinishedReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 7, 1, 9),
    _CsubJobFinishedReason_Type()
)
csubJobFinishedReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubJobFinishedReason.setStatus("current")
if mibBuilder.loadTexts:
    csubJobFinishedReason.setDescription("This object indicates the reason why the system finished executing the subscriber session job: 'invalid' Indicates that the corresponding instance of csubJobState is either 'idle', 'pending', or 'inProgress'. 'other' Indicates that the system finished executing the subscriber session job abnormally for a reason not recognized by this MIB module. 'normal' Indicates that the system finished executing the subscriber session job with no problems. 'aborted' Indicates that the system finished executing the subscriber session job as the result of the EMS/NMS writing 'abort' to the corresponding instance of csubJobControl. 'insufficientResources' Indicates that the system finished executing the subscriber session job abnormally due to insufficient resources to continue. 'error' Indicates that the system encountered an error that prevented it from completing the job.")
_CsubJobMatchParamsTable_Object = MibTable
csubJobMatchParamsTable = _CsubJobMatchParamsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 8)
)
if mibBuilder.loadTexts:
    csubJobMatchParamsTable.setStatus("current")
if mibBuilder.loadTexts:
    csubJobMatchParamsTable.setDescription("This table contains subscriber session job parameters describing match criteria. This table has a sparse-dependent relationship on the csubJobTable, containing a row for each job having a csubJobType of 'query' or 'clear'.")
_CsubJobMatchParamsEntry_Object = MibTableRow
csubJobMatchParamsEntry = _CsubJobMatchParamsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 8, 1)
)
csubJobMatchParamsEntry.setIndexNames(
    (0, "CISCO-SUBSCRIBER-SESSION-MIB", "csubJobId"),
)
if mibBuilder.loadTexts:
    csubJobMatchParamsEntry.setStatus("current")
if mibBuilder.loadTexts:
    csubJobMatchParamsEntry.setDescription("An entry describes a set of subscriber session match criteria. The set contains those subscriber session identities specified by csubJobMatchIdentities. If the corresponding row in the csubJobTable has a csubJobType of 'query', then the system builds a report containing those subscriber sessions matching these criteria. If the corresponding row in the csubJobTable has a csubJobType of 'clear', then the system terminates those subscriber sessions matching these criteria. The system automatically creates an entry when the EMS/NMS sets the corresponding instance of csubJobType to 'query' or 'clear'. Likewise, the system automatically destroys an entry under the following circumstances: 1) The EMS/NMS destroys the corresponding row in the csubJobTable. 2) The EMS/NMS sets the corresponding instance of csubJobType to 'noop'.")


class _CsubJobMatchIdentities_Type(SubSessionIdentities):
    """Custom type csubJobMatchIdentities based on SubSessionIdentities"""
    defaultBinValue = "0"


_CsubJobMatchIdentities_Type.__name__ = "SubSessionIdentities"
_CsubJobMatchIdentities_Object = MibTableColumn
csubJobMatchIdentities = _CsubJobMatchIdentities_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 8, 1, 1),
    _CsubJobMatchIdentities_Type()
)
csubJobMatchIdentities.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobMatchIdentities.setStatus("current")
if mibBuilder.loadTexts:
    csubJobMatchIdentities.setDescription("This object specifies the subscriber identities that the system uses to determine the subscriber sessions the job executes on. Each bit in this bit string corresponds to one or more columns in this table. If the bit is '0', then the value of the corresponding columns are invalid. If the bit is '1', then the value of corresponding columns are valid. The following list specifies the mappings between the bits and the columns: 'subscriberLabel' => csubJobMatchSubscriberLabel 'macAddress' => csubJobMatchMacAddress 'nativeVrf' => csubJobMatchNativeVrf 'nativeIpAddress' => csubJobMatchNativeIpAddrType, csubJobMatchNativeIpAddr, csubJobMatchNativeIpMask, 'domainVrf' => csubJobMatchDomainVrf 'domainIpAddress' => csubJobMatchDomainIpAddrType, csubJobMatchDomainIpAddr, csubJobMatchDomainIpMask 'pbhk' => csubJobMatchPbhk 'remoteId' => csubJobMatchRemoteId 'circuitId' => csubJobMatchCircuitId 'nasPort' => csubJobMatchNasPort 'domain' => csubJobMatchDomain 'username' => csubJobMatchUsername 'acctSessionId' => csubJobMatchAcctSessionId 'dnis' => csubJobMatchDnis 'media' => csubJobMatchMedia 'mlpNegotiated' => csubJobMatchMlpNegotiated 'protocol' => csubJobMatchProtocol 'serviceName' => csubJobMatchServiceName 'dhcpClass' => csubJobMatchDhcpClass 'tunnelName' => csubJobMatchTunnelName Observe that the bit 'ifIndex' has no meaning, as subscriber session jobs do not match against this subscriber session identity.")


class _CsubJobMatchOtherParams_Type(Bits):
    """Custom type csubJobMatchOtherParams based on Bits"""
    defaultBinValue = "0"

    namedValues = NamedValues(
        *(("danglingDuration", 0),
          ("state", 1),
          ("authenticated", 2),
          ("redundancyMode", 3))
    )

_CsubJobMatchOtherParams_Type.__name__ = "Bits"
_CsubJobMatchOtherParams_Object = MibTableColumn
csubJobMatchOtherParams = _CsubJobMatchOtherParams_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 8, 1, 2),
    _CsubJobMatchOtherParams_Type()
)
csubJobMatchOtherParams.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobMatchOtherParams.setStatus("current")
if mibBuilder.loadTexts:
    csubJobMatchOtherParams.setDescription("This object specifies other parameters relating to subscriber sessions a subscriber session job may match against. Each bit in this bit string corresponds to a column in this table. If the bit is '0', then the value of the corresponding column is invalid. If the bit is '1', then the value of the corresponding column represents the value of the parameter identity the system should match against for the corresponding subscriber session job. The following list specifies the mappings between bits and the columns: 'danglingDuration' => csubJobMatchDanglingDuration 'state' => csubJobMatchState 'authenticated' => csubJobMatchAuthenticated 'redundancyMode' => csubJobMatchRedundancyMode")


class _CsubJobMatchSubscriberLabel_Type(SubscriberLabel):
    """Custom type csubJobMatchSubscriberLabel based on SubscriberLabel"""
    defaultValue = 0


_CsubJobMatchSubscriberLabel_Type.__name__ = "SubscriberLabel"
_CsubJobMatchSubscriberLabel_Object = MibTableColumn
csubJobMatchSubscriberLabel = _CsubJobMatchSubscriberLabel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 8, 1, 3),
    _CsubJobMatchSubscriberLabel_Type()
)
csubJobMatchSubscriberLabel.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobMatchSubscriberLabel.setStatus("current")
if mibBuilder.loadTexts:
    csubJobMatchSubscriberLabel.setDescription("This object specifies the subscriber label that the system matches against subscriber sessions in the process of executing a subscriber session job. This value is valid only if the 'subscriberLabel' bit of the corresponding instance of csubJobMatchIdentities is '1'.")


class _CsubJobMatchMacAddress_Type(MacAddress):
    """Custom type csubJobMatchMacAddress based on MacAddress"""
    defaultHexValue = "000000000000"


_CsubJobMatchMacAddress_Type.__name__ = "MacAddress"
_CsubJobMatchMacAddress_Object = MibTableColumn
csubJobMatchMacAddress = _CsubJobMatchMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 8, 1, 4),
    _CsubJobMatchMacAddress_Type()
)
csubJobMatchMacAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobMatchMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    csubJobMatchMacAddress.setDescription("This object specifies the MAC address that the system matches against subscriber sessions in the process of executing a subscriber session job. This value is valid only if the 'macAddress' bit of the corresponding instance of csubJobMatchIdentities is '1'.")


class _CsubJobMatchNativeVrf_Type(SubscriberVRF):
    """Custom type csubJobMatchNativeVrf based on SubscriberVRF"""
    defaultValue = OctetString("")


_CsubJobMatchNativeVrf_Type.__name__ = "SubscriberVRF"
_CsubJobMatchNativeVrf_Object = MibTableColumn
csubJobMatchNativeVrf = _CsubJobMatchNativeVrf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 8, 1, 5),
    _CsubJobMatchNativeVrf_Type()
)
csubJobMatchNativeVrf.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobMatchNativeVrf.setStatus("current")
if mibBuilder.loadTexts:
    csubJobMatchNativeVrf.setDescription("This object specifies the native VRF the system matches against subscriber sessions in the process of executing a subscriber session job. This value is valid only if the 'nativeVrf' bit of the corresponding instance of csubJobMatchIdentities is '1'.")


class _CsubJobMatchNativeIpAddrType_Type(InetAddressType):
    """Custom type csubJobMatchNativeIpAddrType based on InetAddressType"""
    defaultValue = 0


_CsubJobMatchNativeIpAddrType_Type.__name__ = "InetAddressType"
_CsubJobMatchNativeIpAddrType_Object = MibTableColumn
csubJobMatchNativeIpAddrType = _CsubJobMatchNativeIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 8, 1, 6),
    _CsubJobMatchNativeIpAddrType_Type()
)
csubJobMatchNativeIpAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobMatchNativeIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    csubJobMatchNativeIpAddrType.setDescription("This object specifies the type of Internet address specified by csubJobMatchNativeIpAddr and csubJobMatchNativeIpMask. This value is valid only if the 'nativeIpAddress' bit of the corresponding instance of csubJobMatchIdentities is '1'.")


class _CsubJobMatchNativeIpAddr_Type(InetAddress):
    """Custom type csubJobMatchNativeIpAddr based on InetAddress"""
    defaultHexValue = "00"


_CsubJobMatchNativeIpAddr_Type.__name__ = "InetAddress"
_CsubJobMatchNativeIpAddr_Object = MibTableColumn
csubJobMatchNativeIpAddr = _CsubJobMatchNativeIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 8, 1, 7),
    _CsubJobMatchNativeIpAddr_Type()
)
csubJobMatchNativeIpAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobMatchNativeIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    csubJobMatchNativeIpAddr.setDescription("This object specifies the native IP address that the system matches against subscriber sessions in the process of executing a subscriber session job. This value is valid only if the 'nativeIpAddress' bit of the corresponding instance of csubJobMatchIdentities is '1'.")


class _CsubJobMatchNativeIpMask_Type(InetAddress):
    """Custom type csubJobMatchNativeIpMask based on InetAddress"""
    defaultHexValue = "00"


_CsubJobMatchNativeIpMask_Type.__name__ = "InetAddress"
_CsubJobMatchNativeIpMask_Object = MibTableColumn
csubJobMatchNativeIpMask = _CsubJobMatchNativeIpMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 8, 1, 8),
    _CsubJobMatchNativeIpMask_Type()
)
csubJobMatchNativeIpMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobMatchNativeIpMask.setStatus("current")
if mibBuilder.loadTexts:
    csubJobMatchNativeIpMask.setDescription("This object specifies the mask used when matching the native IP address against subscriber sessions in the process of executing a subscriber session job. This value is valid only if the 'nativeIpAddress' bit of the corresponding instance of csubJobMatchIdentities is '1'.")


class _CsubJobMatchDomainVrf_Type(SubscriberVRF):
    """Custom type csubJobMatchDomainVrf based on SubscriberVRF"""
    defaultValue = OctetString("")


_CsubJobMatchDomainVrf_Type.__name__ = "SubscriberVRF"
_CsubJobMatchDomainVrf_Object = MibTableColumn
csubJobMatchDomainVrf = _CsubJobMatchDomainVrf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 8, 1, 9),
    _CsubJobMatchDomainVrf_Type()
)
csubJobMatchDomainVrf.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobMatchDomainVrf.setStatus("current")
if mibBuilder.loadTexts:
    csubJobMatchDomainVrf.setDescription("This object specifies the domain VRF the system matches against subscriber sessions in the process of executing a subscriber session job. This value is valid only if the 'domainVrf' bit of the corresponding instance of csubJobMatchIdentities is '1'.")


class _CsubJobMatchDomainIpAddrType_Type(InetAddressType):
    """Custom type csubJobMatchDomainIpAddrType based on InetAddressType"""
    defaultValue = 0


_CsubJobMatchDomainIpAddrType_Type.__name__ = "InetAddressType"
_CsubJobMatchDomainIpAddrType_Object = MibTableColumn
csubJobMatchDomainIpAddrType = _CsubJobMatchDomainIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 8, 1, 10),
    _CsubJobMatchDomainIpAddrType_Type()
)
csubJobMatchDomainIpAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobMatchDomainIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    csubJobMatchDomainIpAddrType.setDescription("This object specifies the type of Internet address specified by csubJobMatchDomainIpAddr and csubJobMatchDomainIpMask. This value is valid only if the 'domainIpAddress' bit of the corresponding instance of csubJobMatchIdentities is '1'.")


class _CsubJobMatchDomainIpAddr_Type(InetAddress):
    """Custom type csubJobMatchDomainIpAddr based on InetAddress"""
    defaultHexValue = "00"


_CsubJobMatchDomainIpAddr_Type.__name__ = "InetAddress"
_CsubJobMatchDomainIpAddr_Object = MibTableColumn
csubJobMatchDomainIpAddr = _CsubJobMatchDomainIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 8, 1, 11),
    _CsubJobMatchDomainIpAddr_Type()
)
csubJobMatchDomainIpAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobMatchDomainIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    csubJobMatchDomainIpAddr.setDescription("This object specifies the domain IP address that the system matches against subscriber sessions in the process of executing a subscriber session job. This value is valid only if the 'domainIpAddress' bit of the corresponding instance of csubJobMatchIdentities is '1'.")


class _CsubJobMatchDomainIpMask_Type(InetAddress):
    """Custom type csubJobMatchDomainIpMask based on InetAddress"""
    defaultHexValue = "00"


_CsubJobMatchDomainIpMask_Type.__name__ = "InetAddress"
_CsubJobMatchDomainIpMask_Object = MibTableColumn
csubJobMatchDomainIpMask = _CsubJobMatchDomainIpMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 8, 1, 12),
    _CsubJobMatchDomainIpMask_Type()
)
csubJobMatchDomainIpMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobMatchDomainIpMask.setStatus("current")
if mibBuilder.loadTexts:
    csubJobMatchDomainIpMask.setDescription("This object specifies the mask used when matching the domain IP address against subscriber sessions in the process of executing a subscriber session job. This value is valid only if the 'domainIpAddress' bit of the corresponding instance of csubJobMatchIdentities is '1'.")


class _CsubJobMatchPbhk_Type(SubscriberPbhk):
    """Custom type csubJobMatchPbhk based on SubscriberPbhk"""
    defaultHexValue = "000000000000"


_CsubJobMatchPbhk_Type.__name__ = "SubscriberPbhk"
_CsubJobMatchPbhk_Object = MibTableColumn
csubJobMatchPbhk = _CsubJobMatchPbhk_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 8, 1, 13),
    _CsubJobMatchPbhk_Type()
)
csubJobMatchPbhk.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobMatchPbhk.setStatus("current")
if mibBuilder.loadTexts:
    csubJobMatchPbhk.setDescription("This object specifies the PBHK that the system matches against subscriber sessions in the process of executing a subscriber session job. This value is valid only if the 'pbhk' bit of the corresponding instance of csubJobMatchIdentities is '1'.")


class _CsubJobMatchRemoteId_Type(SubscriberRemoteId):
    """Custom type csubJobMatchRemoteId based on SubscriberRemoteId"""
    defaultValue = OctetString("")


_CsubJobMatchRemoteId_Type.__name__ = "SubscriberRemoteId"
_CsubJobMatchRemoteId_Object = MibTableColumn
csubJobMatchRemoteId = _CsubJobMatchRemoteId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 8, 1, 14),
    _CsubJobMatchRemoteId_Type()
)
csubJobMatchRemoteId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobMatchRemoteId.setStatus("current")
if mibBuilder.loadTexts:
    csubJobMatchRemoteId.setDescription("This object specifies the Remote-Id the system matches against subscriber sessions in the process of executing a subscriber session job. This value is valid only if the 'remoteId' bit of the corresponding instance of csubJobMatchIdentities is '1'.")


class _CsubJobMatchCircuitId_Type(SubscriberCircuitId):
    """Custom type csubJobMatchCircuitId based on SubscriberCircuitId"""
    defaultValue = OctetString("")


_CsubJobMatchCircuitId_Type.__name__ = "SubscriberCircuitId"
_CsubJobMatchCircuitId_Object = MibTableColumn
csubJobMatchCircuitId = _CsubJobMatchCircuitId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 8, 1, 15),
    _CsubJobMatchCircuitId_Type()
)
csubJobMatchCircuitId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobMatchCircuitId.setStatus("current")
if mibBuilder.loadTexts:
    csubJobMatchCircuitId.setDescription("This object specifies the Circuit-Id the system matches against subscriber sessions in the process of executing a subscriber session job. This value is valid only if the 'circuitId' bit of the corresponding instance of csubJobMatchIdentities is '1'.")


class _CsubJobMatchNasPort_Type(SubscriberNasPort):
    """Custom type csubJobMatchNasPort based on SubscriberNasPort"""
    defaultHexValue = "00"


_CsubJobMatchNasPort_Type.__name__ = "SubscriberNasPort"
_CsubJobMatchNasPort_Object = MibTableColumn
csubJobMatchNasPort = _CsubJobMatchNasPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 8, 1, 16),
    _CsubJobMatchNasPort_Type()
)
csubJobMatchNasPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobMatchNasPort.setStatus("current")
if mibBuilder.loadTexts:
    csubJobMatchNasPort.setDescription("This object specifies the NAS port-identifier the system matches against subscriber sessions in the process of executing a subscriber session job. This value is valid only if the 'nasPort' bit of the corresponding instance of csubJobMatchIdentities is '1'.")


class _CsubJobMatchDomain_Type(SubscriberDomain):
    """Custom type csubJobMatchDomain based on SubscriberDomain"""
    defaultValue = OctetString("")


_CsubJobMatchDomain_Type.__name__ = "SubscriberDomain"
_CsubJobMatchDomain_Object = MibTableColumn
csubJobMatchDomain = _CsubJobMatchDomain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 8, 1, 17),
    _CsubJobMatchDomain_Type()
)
csubJobMatchDomain.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobMatchDomain.setStatus("current")
if mibBuilder.loadTexts:
    csubJobMatchDomain.setDescription("This object specifies the domain the system matches against subscriber sessions in the process of executing a subscriber session job. This value is valid only if the 'domain' bit of the corresponding instance of csubJobMatchIdentities is '1'.")


class _CsubJobMatchUsername_Type(SubscriberUsername):
    """Custom type csubJobMatchUsername based on SubscriberUsername"""
    defaultValue = OctetString("")


_CsubJobMatchUsername_Type.__name__ = "SubscriberUsername"
_CsubJobMatchUsername_Object = MibTableColumn
csubJobMatchUsername = _CsubJobMatchUsername_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 8, 1, 18),
    _CsubJobMatchUsername_Type()
)
csubJobMatchUsername.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobMatchUsername.setStatus("current")
if mibBuilder.loadTexts:
    csubJobMatchUsername.setDescription("This object specifies the username the system matches against subscriber sessions in the process of executing a subscriber session job. This value is valid only if the 'username' bit of the corresponding instance of csubJobMatchIdentities is '1'.")


class _CsubJobMatchAcctSessionId_Type(SubscriberAcctSessionId):
    """Custom type csubJobMatchAcctSessionId based on SubscriberAcctSessionId"""
    defaultValue = 0


_CsubJobMatchAcctSessionId_Type.__name__ = "SubscriberAcctSessionId"
_CsubJobMatchAcctSessionId_Object = MibTableColumn
csubJobMatchAcctSessionId = _CsubJobMatchAcctSessionId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 8, 1, 20),
    _CsubJobMatchAcctSessionId_Type()
)
csubJobMatchAcctSessionId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobMatchAcctSessionId.setStatus("current")
if mibBuilder.loadTexts:
    csubJobMatchAcctSessionId.setDescription("This object specifies the accounting session identifier the system matches against subscriber sessions in the process of executing a subscriber session job. This value is valid only if the 'accountingSid' bit of the corresponding instance of csubJobMatchIdentities is '1'.")


class _CsubJobMatchDnis_Type(SubscriberDnis):
    """Custom type csubJobMatchDnis based on SubscriberDnis"""
    defaultValue = OctetString("")


_CsubJobMatchDnis_Type.__name__ = "SubscriberDnis"
_CsubJobMatchDnis_Object = MibTableColumn
csubJobMatchDnis = _CsubJobMatchDnis_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 8, 1, 21),
    _CsubJobMatchDnis_Type()
)
csubJobMatchDnis.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobMatchDnis.setStatus("current")
if mibBuilder.loadTexts:
    csubJobMatchDnis.setDescription("This object specifies the DNIS number the system matches against subscriber sessions in the process of executing a subscriber session job. This value is valid only if the 'dnis' bit of the corresponding instance of csubJobMatchIdentities is '1'.")


class _CsubJobMatchMedia_Type(SubscriberMediaType):
    """Custom type csubJobMatchMedia based on SubscriberMediaType"""
    defaultValue = 1


_CsubJobMatchMedia_Type.__name__ = "SubscriberMediaType"
_CsubJobMatchMedia_Object = MibTableColumn
csubJobMatchMedia = _CsubJobMatchMedia_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 8, 1, 22),
    _CsubJobMatchMedia_Type()
)
csubJobMatchMedia.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobMatchMedia.setStatus("current")
if mibBuilder.loadTexts:
    csubJobMatchMedia.setDescription("This object specifies the media type the system matches against subscriber sessions in the process of executing a subscriber session job. This value is valid only if the 'media' bit of the corresponding instance of csubJobMatchIdentities is '1'.")


class _CsubJobMatchMlpNegotiated_Type(TruthValue):
    """Custom type csubJobMatchMlpNegotiated based on TruthValue"""
    defaultValue = 2


_CsubJobMatchMlpNegotiated_Type.__name__ = "TruthValue"
_CsubJobMatchMlpNegotiated_Object = MibTableColumn
csubJobMatchMlpNegotiated = _CsubJobMatchMlpNegotiated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 8, 1, 23),
    _CsubJobMatchMlpNegotiated_Type()
)
csubJobMatchMlpNegotiated.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobMatchMlpNegotiated.setStatus("current")
if mibBuilder.loadTexts:
    csubJobMatchMlpNegotiated.setDescription("This object specifies the MLP negotiated flag the system matches against subscriber sessions in the process of executing a subscriber session job. This value is valid only if the 'mlpNegotiated' bit of the corresponding instance of csubJobMatchIdentities is '1'.")


class _CsubJobMatchProtocol_Type(SubscriberProtocolType):
    """Custom type csubJobMatchProtocol based on SubscriberProtocolType"""
    defaultValue = 1


_CsubJobMatchProtocol_Type.__name__ = "SubscriberProtocolType"
_CsubJobMatchProtocol_Object = MibTableColumn
csubJobMatchProtocol = _CsubJobMatchProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 8, 1, 24),
    _CsubJobMatchProtocol_Type()
)
csubJobMatchProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobMatchProtocol.setStatus("current")
if mibBuilder.loadTexts:
    csubJobMatchProtocol.setDescription("This object specifies the protocol type the system matches against subscriber sessions in the process of executing a subscriber session job. This value is valid only if the 'protocol' bit of the corresponding instance of csubJobMatchIdentities is '1'.")


class _CsubJobMatchServiceName_Type(CbpElementName):
    """Custom type csubJobMatchServiceName based on CbpElementName"""
    defaultValue = OctetString("")


_CsubJobMatchServiceName_Type.__name__ = "CbpElementName"
_CsubJobMatchServiceName_Object = MibTableColumn
csubJobMatchServiceName = _CsubJobMatchServiceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 8, 1, 25),
    _CsubJobMatchServiceName_Type()
)
csubJobMatchServiceName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobMatchServiceName.setStatus("current")
if mibBuilder.loadTexts:
    csubJobMatchServiceName.setDescription("This object specifies the service name the system matches against subscriber sessions in the process of executing a subscriber session job. This value is valid only if the 'serviceName' bit of the corresponding instance of csubJobMatchIdentities is '1'.")


class _CsubJobMatchDhcpClass_Type(SubscriberDhcpClass):
    """Custom type csubJobMatchDhcpClass based on SubscriberDhcpClass"""
    defaultValue = OctetString("")


_CsubJobMatchDhcpClass_Type.__name__ = "SubscriberDhcpClass"
_CsubJobMatchDhcpClass_Object = MibTableColumn
csubJobMatchDhcpClass = _CsubJobMatchDhcpClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 8, 1, 26),
    _CsubJobMatchDhcpClass_Type()
)
csubJobMatchDhcpClass.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobMatchDhcpClass.setStatus("current")
if mibBuilder.loadTexts:
    csubJobMatchDhcpClass.setDescription("This object specifies the DHCP class name the system matches against subscriber sessions in the process of executing a subscriber session job. This value is valid only if the 'dhcpClass' bit of the corresponding instance of csubJobMatchIdentities is '1'.")


class _CsubJobMatchTunnelName_Type(SubscriberTunnelName):
    """Custom type csubJobMatchTunnelName based on SubscriberTunnelName"""
    defaultValue = OctetString("")


_CsubJobMatchTunnelName_Type.__name__ = "SubscriberTunnelName"
_CsubJobMatchTunnelName_Object = MibTableColumn
csubJobMatchTunnelName = _CsubJobMatchTunnelName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 8, 1, 27),
    _CsubJobMatchTunnelName_Type()
)
csubJobMatchTunnelName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobMatchTunnelName.setStatus("current")
if mibBuilder.loadTexts:
    csubJobMatchTunnelName.setDescription("This object specifies the tunnel name the system matches against subscriber session in the process of executing a subscriber session job. This value is valid only if the 'tunnelName' bit of the corresponding instance of csubJobMatchIdentities is '1'.")


class _CsubJobMatchDanglingDuration_Type(Unsigned32):
    """Custom type csubJobMatchDanglingDuration based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3600),
    )


_CsubJobMatchDanglingDuration_Type.__name__ = "Unsigned32"
_CsubJobMatchDanglingDuration_Object = MibTableColumn
csubJobMatchDanglingDuration = _CsubJobMatchDanglingDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 8, 1, 28),
    _CsubJobMatchDanglingDuration_Type()
)
csubJobMatchDanglingDuration.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobMatchDanglingDuration.setStatus("current")
if mibBuilder.loadTexts:
    csubJobMatchDanglingDuration.setDescription("This object specifies the minimum interval of time a subscriber session can remain dangling in order for the system to consider it a match in the process of executing a subscriber session job. A 'dangling' subscriber session is one in the PENDING state. The value '0' cannot be written to an instance of this object. However, it serves as a convenient value when the column is not valid. This value is valid only if the 'danglingDuration' bit of the corresponding instance of csubJobMatchOtherParams is '1'.")


class _CsubJobMatchState_Type(SubSessionState):
    """Custom type csubJobMatchState based on SubSessionState"""
    defaultValue = 1


_CsubJobMatchState_Type.__name__ = "SubSessionState"
_CsubJobMatchState_Object = MibTableColumn
csubJobMatchState = _CsubJobMatchState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 8, 1, 29),
    _CsubJobMatchState_Type()
)
csubJobMatchState.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobMatchState.setStatus("current")
if mibBuilder.loadTexts:
    csubJobMatchState.setDescription("This object specifies the state of a subscriber session in order for the system to consider a match in the process of executing a subscriber session job. The value 'other' is not valid and an implementation should not allow it to be written to this column. This value is valid only if the 'state' bit of the corresponding instance of csubJobMatchOtherParams is '1'.")


class _CsubJobMatchAuthenticated_Type(TruthValue):
    """Custom type csubJobMatchAuthenticated based on TruthValue"""
    defaultValue = 2


_CsubJobMatchAuthenticated_Type.__name__ = "TruthValue"
_CsubJobMatchAuthenticated_Object = MibTableColumn
csubJobMatchAuthenticated = _CsubJobMatchAuthenticated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 8, 1, 30),
    _CsubJobMatchAuthenticated_Type()
)
csubJobMatchAuthenticated.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobMatchAuthenticated.setStatus("current")
if mibBuilder.loadTexts:
    csubJobMatchAuthenticated.setDescription("This object specifies whether a subscriber session should be unauthenticated for the system to consider a match in the process of executing a subscriber session job. If this column is 'false', then the subscriber session job matches subscriber sessions that are unauthenticated. If this column is 'true', then the subscriber session job matches subscriber session that are authenticated. This value is valid only if the 'authenticated' bit of the corresponding instance of csubJobMatchParams is '1'.")


class _CsubJobMatchRedundancyMode_Type(SubSessionRedundancyMode):
    """Custom type csubJobMatchRedundancyMode based on SubSessionRedundancyMode"""
    defaultValue = 2


_CsubJobMatchRedundancyMode_Type.__name__ = "SubSessionRedundancyMode"
_CsubJobMatchRedundancyMode_Object = MibTableColumn
csubJobMatchRedundancyMode = _CsubJobMatchRedundancyMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 8, 1, 31),
    _CsubJobMatchRedundancyMode_Type()
)
csubJobMatchRedundancyMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobMatchRedundancyMode.setStatus("current")
if mibBuilder.loadTexts:
    csubJobMatchRedundancyMode.setDescription("This object specifies the redudancy mode of the subscriber session in order for the system to consider a match in the process of executing a subscriber session job. The value 'other' is not valid and an implementation should not allow it to be written to this column. This value is valid only if the 'redundancyMode' bit of the corresponding instance of csubJobMatchOtherParams is '1'.")
_CsubJobQueryParamsTable_Object = MibTable
csubJobQueryParamsTable = _CsubJobQueryParamsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 9)
)
if mibBuilder.loadTexts:
    csubJobQueryParamsTable.setStatus("current")
if mibBuilder.loadTexts:
    csubJobQueryParamsTable.setDescription("This table contains subscriber session job parameters describing query parameters. This table has a sparse-dependent relationship on the csubJobTable, containing a row for each job having a csubJobType of 'query'.")
_CsubJobQueryParamsEntry_Object = MibTableRow
csubJobQueryParamsEntry = _CsubJobQueryParamsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 9, 1)
)
csubJobQueryParamsEntry.setIndexNames(
    (0, "CISCO-SUBSCRIBER-SESSION-MIB", "csubJobId"),
)
if mibBuilder.loadTexts:
    csubJobQueryParamsEntry.setStatus("current")
if mibBuilder.loadTexts:
    csubJobQueryParamsEntry.setDescription("An entry describes a set of subscriber session query parameters. The system automatically creates an entry when the EMS/NMS sets the corresponding instance of csubJobType to 'query'. Likewise, the system automatically destroys an entry under the following circumstances: 1) The EMS/NMS destroys the corresponding row in the csubJobTable. 2) The EMS/NMS sets the corresponding instance of csubJobType to 'noop' or 'clear'.")


class _CsubJobQuerySortKey1_Type(SubSessionIdentity):
    """Custom type csubJobQuerySortKey1 based on SubSessionIdentity"""
    defaultValue = 3


_CsubJobQuerySortKey1_Type.__name__ = "SubSessionIdentity"
_CsubJobQuerySortKey1_Object = MibTableColumn
csubJobQuerySortKey1 = _CsubJobQuerySortKey1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 9, 1, 1),
    _CsubJobQuerySortKey1_Type()
)
csubJobQuerySortKey1.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobQuerySortKey1.setStatus("current")
if mibBuilder.loadTexts:
    csubJobQuerySortKey1.setDescription("This object specifies the first subscriber identity that the system uses when sorting subscriber sessions into the final report corresponding to a subscriber session query. It is not valid to set this column to 'other' or 'ifIndex'.")


class _CsubJobQuerySortKey2_Type(SubSessionIdentity):
    """Custom type csubJobQuerySortKey2 based on SubSessionIdentity"""
    defaultValue = 1


_CsubJobQuerySortKey2_Type.__name__ = "SubSessionIdentity"
_CsubJobQuerySortKey2_Object = MibTableColumn
csubJobQuerySortKey2 = _CsubJobQuerySortKey2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 9, 1, 2),
    _CsubJobQuerySortKey2_Type()
)
csubJobQuerySortKey2.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobQuerySortKey2.setStatus("current")
if mibBuilder.loadTexts:
    csubJobQuerySortKey2.setDescription("This object specifies the second subscriber identity that the system uses when sorting subscriber sessions into the final report corresponding to a subscriber session query. If it is the desire to have the final report sorted on a single subscriber identity, then this column should be 'other'.")


class _CsubJobQuerySortKey3_Type(SubSessionIdentity):
    """Custom type csubJobQuerySortKey3 based on SubSessionIdentity"""
    defaultValue = 1


_CsubJobQuerySortKey3_Type.__name__ = "SubSessionIdentity"
_CsubJobQuerySortKey3_Object = MibTableColumn
csubJobQuerySortKey3 = _CsubJobQuerySortKey3_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 9, 1, 3),
    _CsubJobQuerySortKey3_Type()
)
csubJobQuerySortKey3.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csubJobQuerySortKey3.setStatus("current")
if mibBuilder.loadTexts:
    csubJobQuerySortKey3.setDescription("This object specifies the third subscriber identity that the system uses when sorting subscriber sessions into the final report corresponding to a subscriber session query. If it is the desire to have the final report sorted on one or two subscriber identities, then this column should be 'other'.")
_CsubJobQueryResultingReportSize_Type = Gauge32
_CsubJobQueryResultingReportSize_Object = MibTableColumn
csubJobQueryResultingReportSize = _CsubJobQueryResultingReportSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 9, 1, 4),
    _CsubJobQueryResultingReportSize_Type()
)
csubJobQueryResultingReportSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubJobQueryResultingReportSize.setStatus("current")
if mibBuilder.loadTexts:
    csubJobQueryResultingReportSize.setDescription("This object indicates the number of subscriber sessions that matched the corresponding subscriber session query. The value of this column should be '0' unless the corresponding value of csubJobState is 'finished'. The value of this column should be '0' after the EMS/NMS sets the corresponding csubJobControl to 'release'.")
_CsubJobQueueTable_Object = MibTable
csubJobQueueTable = _CsubJobQueueTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 10)
)
if mibBuilder.loadTexts:
    csubJobQueueTable.setStatus("current")
if mibBuilder.loadTexts:
    csubJobQueueTable.setDescription("This table lists the subscriber session jobs currently pending in the subscriber session job queue.")
_CsubJobQueueEntry_Object = MibTableRow
csubJobQueueEntry = _CsubJobQueueEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 10, 1)
)
csubJobQueueEntry.setIndexNames(
    (0, "CISCO-SUBSCRIBER-SESSION-MIB", "csubJobQueueNumber"),
)
if mibBuilder.loadTexts:
    csubJobQueueEntry.setStatus("current")
if mibBuilder.loadTexts:
    csubJobQueueEntry.setDescription("An entry describing an subscriber session job in the subscriber session job queue. The system creates an entry in this table when it places a subscriber session job on the subscriber session job queue. It does this when the EMS/NMS sets an instance of csubJobControl to 'start' and the system is already executing a subscriber session job. Likewise, the system destroys an entry when it removes it from the queue. This occurs under the following circumstances: 1) The system has finished executing a job, for whatever reason, and is ready to start executing the job at the head of the queue. 2) The EMS/NMS has set an instance of csubJobControl to 'abort' for a job that was on the queue.")


class _CsubJobQueueNumber_Type(Unsigned32):
    """Custom type csubJobQueueNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CsubJobQueueNumber_Type.__name__ = "Unsigned32"
_CsubJobQueueNumber_Object = MibTableColumn
csubJobQueueNumber = _CsubJobQueueNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 10, 1, 1),
    _CsubJobQueueNumber_Type()
)
csubJobQueueNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csubJobQueueNumber.setStatus("current")
if mibBuilder.loadTexts:
    csubJobQueueNumber.setDescription("This object indicates an positive, integer-value that uniquely identifies the entry in the table. The value of this object starts at '1' and monotonically increases for each subscriber session job inserted into the subscriber session job queue. If the value of this object is '4294967295', the system will reset it to '1' when it inserts the next subscriber session job into the subscriber session job queue.")
_CsubJobQueueJobId_Type = SubscriberJobIdentifier
_CsubJobQueueJobId_Object = MibTableColumn
csubJobQueueJobId = _CsubJobQueueJobId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 10, 1, 2),
    _CsubJobQueueJobId_Type()
)
csubJobQueueJobId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubJobQueueJobId.setStatus("current")
if mibBuilder.loadTexts:
    csubJobQueueJobId.setDescription("This object indicates the identifier associated with the subscriber session job.")
_CsubJobReportTable_Object = MibTable
csubJobReportTable = _CsubJobReportTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 11)
)
if mibBuilder.loadTexts:
    csubJobReportTable.setStatus("current")
if mibBuilder.loadTexts:
    csubJobReportTable.setDescription("This table contains the reports corresponding to subscriber session jobs that have a csubJobType of 'query' and csubJobState of 'finished'. This table has an expansion dependent relationship on the csubJobTable, containing zero or more rows for each job.")
_CsubJobReportEntry_Object = MibTableRow
csubJobReportEntry = _CsubJobReportEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 11, 1)
)
csubJobReportEntry.setIndexNames(
    (0, "CISCO-SUBSCRIBER-SESSION-MIB", "csubJobId"),
    (0, "CISCO-SUBSCRIBER-SESSION-MIB", "csubJobReportId"),
)
if mibBuilder.loadTexts:
    csubJobReportEntry.setStatus("current")
if mibBuilder.loadTexts:
    csubJobReportEntry.setDescription("An entry describes a subscriber session that satisfied the match criteria specified by the corresponding job. The system creates an entry for each subscriber session that satisfied the specified match criteria of a subscriber session job having a csubJobType of 'query'. However, it does not create these entries until after the system has successfully executed the subscriber session job. The system destroys an entry under the following circumstances: 1) The corresponding subscriber session job has been destroyed by the EMS/NMS. 2) The value of csubJobMaxLife is non-zero and the age of the report has reached the specified maximum life. 3) The EMS/NMS has set the corresponding instance of csubJobControl to 'release'. 4) The EMS/NMS has restarted the corresponding subscriber session job (i.e., has set the corresponding instance of csubJobControl to 'start').")


class _CsubJobReportId_Type(Unsigned32):
    """Custom type csubJobReportId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CsubJobReportId_Type.__name__ = "Unsigned32"
_CsubJobReportId_Object = MibTableColumn
csubJobReportId = _CsubJobReportId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 11, 1, 1),
    _CsubJobReportId_Type()
)
csubJobReportId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csubJobReportId.setStatus("current")
if mibBuilder.loadTexts:
    csubJobReportId.setDescription("This object indicates an arbitrary, positive, integer-value that uniquely identifies this entry in a report. This auxiliary value is necessary, as the corresponding subscriber session job can specify up to three subscriber identities on which to sort the subscriber sessions that end up in the final report.")
_CsubJobReportSession_Type = InterfaceIndex
_CsubJobReportSession_Object = MibTableColumn
csubJobReportSession = _CsubJobReportSession_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 3, 11, 1, 2),
    _CsubJobReportSession_Type()
)
csubJobReportSession.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csubJobReportSession.setStatus("current")
if mibBuilder.loadTexts:
    csubJobReportSession.setDescription("This object indicates the ifIndex-value assigned to the subscriber session that satisfied the match criteria specified by the corresponding subscriber session job having a csubJobType of 'query'.")
_CsubAggThresh_ObjectIdentity = ObjectIdentity
csubAggThresh = _CsubAggThresh_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 4)
)
_CsubAggStatsThreshNotifEnable_Type = TruthValue
_CsubAggStatsThreshNotifEnable_Object = MibScalar
csubAggStatsThreshNotifEnable = _CsubAggStatsThreshNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 1, 4, 1),
    _CsubAggStatsThreshNotifEnable_Type()
)
csubAggStatsThreshNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csubAggStatsThreshNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsThreshNotifEnable.setDescription("This object enables or disables the generation of any of the csubAggStats* threshold notifications.")
_CiscoSubscriberSessionMIBConform_ObjectIdentity = ObjectIdentity
ciscoSubscriberSessionMIBConform = _CiscoSubscriberSessionMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 2)
)
_CiscoSubscriberSessionMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoSubscriberSessionMIBCompliances = _CiscoSubscriberSessionMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 2, 1)
)
_CiscoSubscriberSessionMIBGroups_ObjectIdentity = ObjectIdentity
ciscoSubscriberSessionMIBGroups = _CiscoSubscriberSessionMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 2, 2)
)

# Managed Objects groups

csubSessionGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 2, 2, 1)
)
csubSessionGroup.setObjects(
      *(("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionType"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionIpAddrAssignment"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionState"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionAuthenticated"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionRedundancyMode"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionCreationTime"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionDerivedCfg"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionAvailableIdentities"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionSubscriberLabel"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionMacAddress"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionNativeVrf"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionNativeIpAddrType"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionNativeIpAddr"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionNativeIpMask"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionDomainVrf"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionDomainIpAddrType"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionDomainIpAddr"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionDomainIpMask"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionPbhk"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionRemoteId"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionCircuitId"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionNasPort"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionDomain"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionUsername"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionAcctSessionId"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionDnis"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionMedia"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionMlpNegotiated"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionProtocol"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionDhcpClass"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionTunnelName"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionIfIndex"))
)
if mibBuilder.loadTexts:
    csubSessionGroup.setStatus("current")
if mibBuilder.loadTexts:
    csubSessionGroup.setDescription("This group contains objects that describe subscriber sessions.")

csubAggStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 2, 2, 2)
)
csubAggStatsGroup.setObjects(
      *(("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsPendingSessions"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsUpSessions"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsAuthSessions"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsRedSessions"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsHighUpSessions"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsAvgSessionUptime"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsAvgSessionRPM"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsAvgSessionRPH"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsThrottleEngagements"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsTotalCreatedSessions"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsTotalFailedSessions"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsTotalUpSessions"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsTotalAuthSessions"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsTotalDiscSessions"))
)
if mibBuilder.loadTexts:
    csubAggStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsGroup.setDescription("This group contains objects describing aggregated statistics relating to subscriber sessions maintained by a system.")

csubAggStatsCurrGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 2, 2, 3)
)
csubAggStatsCurrGroup.setObjects(
      *(("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsCurrTimeElapsed"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsCurrValidIntervals"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsCurrInvalidIntervals"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsCurrCreatedSessions"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsCurrFailedSessions"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsCurrUpSessions"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsCurrAuthSessions"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsCurrDiscSessions"))
)
if mibBuilder.loadTexts:
    csubAggStatsCurrGroup.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsCurrGroup.setDescription("This group contains objects describing aggregated statistics for the current 15-minute performance data collection interval.")

csubAggStatsIntGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 2, 2, 4)
)
csubAggStatsIntGroup.setObjects(
      *(("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsIntValid"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsIntCreatedSessions"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsIntFailedSessions"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsIntUpSessions"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsIntAuthSessions"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsIntDiscSessions"))
)
if mibBuilder.loadTexts:
    csubAggStatsIntGroup.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsIntGroup.setDescription("This group contains objects describing aggregated statistics for as many as 96 previous 15-minute performance data collection intervals.")

csubAggStatsDayGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 2, 2, 5)
)
csubAggStatsDayGroup.setObjects(
      *(("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsDayCreatedSessions"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsDayFailedSessions"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsDayUpSessions"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsDayAuthSessions"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsDayDiscSessions"))
)
if mibBuilder.loadTexts:
    csubAggStatsDayGroup.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsDayGroup.setDescription("This group contains objects describing aggregated statistics for the last 24-hour performance data collection interval (which ends with the last 15-minute performance data collection interval.")

csubJobGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 2, 2, 6)
)
csubJobGroup.setObjects(
      *(("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobFinishedNotifyEnable"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobIndexedAttributes"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobIdNext"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobMaxNumber"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobMaxLife"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobCount"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobStatus"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobStorage"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobType"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobControl"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobState"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobStartedTime"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobFinishedTime"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobFinishedReason"))
)
if mibBuilder.loadTexts:
    csubJobGroup.setStatus("current")
if mibBuilder.loadTexts:
    csubJobGroup.setDescription("This group contains objects describing subscriber session jobs.")

csubJobMatchParamsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 2, 2, 7)
)
csubJobMatchParamsGroup.setObjects(
      *(("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobMatchIdentities"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobMatchOtherParams"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobMatchSubscriberLabel"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobMatchMacAddress"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobMatchNativeVrf"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobMatchNativeIpAddrType"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobMatchNativeIpAddr"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobMatchNativeIpMask"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobMatchDomainVrf"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobMatchDomainIpAddrType"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobMatchDomainIpAddr"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobMatchDomainIpMask"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobMatchPbhk"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobMatchRemoteId"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobMatchCircuitId"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobMatchNasPort"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobMatchDomain"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobMatchUsername"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobMatchAcctSessionId"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobMatchDnis"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobMatchMedia"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobMatchMlpNegotiated"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobMatchProtocol"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobMatchServiceName"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobMatchDhcpClass"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobMatchTunnelName"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobMatchDanglingDuration"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobMatchState"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobMatchAuthenticated"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobMatchRedundancyMode"))
)
if mibBuilder.loadTexts:
    csubJobMatchParamsGroup.setStatus("current")
if mibBuilder.loadTexts:
    csubJobMatchParamsGroup.setDescription("This group contains objects describing match parameters used by 'query' and 'clear' subscriber session jobs.")

csubJobQueryParamsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 2, 2, 8)
)
csubJobQueryParamsGroup.setObjects(
      *(("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobQuerySortKey1"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobQuerySortKey2"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobQuerySortKey3"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobQueryResultingReportSize"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobReportSession"))
)
if mibBuilder.loadTexts:
    csubJobQueryParamsGroup.setStatus("current")
if mibBuilder.loadTexts:
    csubJobQueryParamsGroup.setDescription("This group contains objects describing parameters used by the 'query' subscriber session jobs.")

csubJobQueueGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 2, 2, 9)
)
csubJobQueueGroup.setObjects(
    ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobQueueJobId")
)
if mibBuilder.loadTexts:
    csubJobQueueGroup.setStatus("current")
if mibBuilder.loadTexts:
    csubJobQueueGroup.setDescription("This group contains objects describing the subscriber session job queue.")

csubAggStatsThreshGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 2, 2, 11)
)
csubAggStatsThreshGroup.setObjects(
      *(("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionRisingThresh"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionFallingThresh"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionDeltaPercentFallingThresh"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionThreshEvalInterval"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsThreshNotifEnable"))
)
if mibBuilder.loadTexts:
    csubAggStatsThreshGroup.setStatus("current")
if mibBuilder.loadTexts:
    csubAggStatsThreshGroup.setDescription("This group contains objects describing the subscriber session aggregation stats thresholds.")


# Notification objects

csubJobFinishedNotify = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 0, 1)
)
csubJobFinishedNotify.setObjects(
      *(("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobStartedTime"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobFinishedTime"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobFinishedReason"))
)
if mibBuilder.loadTexts:
    csubJobFinishedNotify.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    csubJobFinishedNotify.setDescription("The system generates this notification when the system finishes executing a subscriber session job, provided the value of csubJobFinishedNotifyEnable is 'true'. The notification indicates the following additional data: csubJobStartedTime The value of sysUpTime when the system started executing the subscriber session job. csubJobFinishedTime The value of sysUpTime when the system finished executing the subscriber session job, for whatever reason. csubJobFinishedReason The reason why the system finished executing the subscriber session job.")

csubSessionRisingNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 0, 2)
)
csubSessionRisingNotif.setObjects(
      *(("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsUpSessions"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionRisingThresh"))
)
if mibBuilder.loadTexts:
    csubSessionRisingNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    csubSessionRisingNotif.setDescription("This notification is generated when the value of csubAggStatsThreshNotifEnable is 'true' AND the value of csubSessionRisingThresh is non-zero AND the current value csubAggStatsUpSessions is greater than or equal to the corresponding value of csubSessionRisingThresh and the previous sample of csubAggStatsUpSessions was less than csubSessionRisingThresh.")

csubSessionFallingNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 0, 3)
)
csubSessionFallingNotif.setObjects(
      *(("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsUpSessions"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionFallingThresh"))
)
if mibBuilder.loadTexts:
    csubSessionFallingNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    csubSessionFallingNotif.setDescription("This notification is generated when the value of csubAggStatsThreshNotifEnable is 'true' AND the value of csubSessionFallingThresh is non-zero AND the current value csubAggStatsUpSessions is less than or equal to the corresponding value of csubSessionFallingThresh and the previous sample of csubAggStatsUpSessions was greater than csubSessionFallingThresh.")

csubSessionDeltaPercentFallingThreshNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 0, 4)
)
csubSessionDeltaPercentFallingThreshNotif.setObjects(
      *(("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsUpSessions"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionDeltaPercentFallingThresh"))
)
if mibBuilder.loadTexts:
    csubSessionDeltaPercentFallingThreshNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    csubSessionDeltaPercentFallingThreshNotif.setDescription("This notification is generated when the value of csubAggStatsThreshNotifEnable is 'true' AND the value of csubSessionDeltaPercentFallingThresh is non-zero AND If the delta_percent value of the current evaluation interval is greater than the value of csubSessionDeltaPercentFallingThresh. The delta as a percentage of csubAggStatsUpSessions (delta_percent) is calculated as follows: current value of csubAggStatsUpSessions = value(n) previous sampled value of csubAggStatsUpSessions = value(n-1) delta_percent = ((value(n-1) - value(n)) / value(n-1)) * 100")


# Notifications groups

csubJobNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 2, 2, 10)
)
csubJobNotifGroup.setObjects(
    ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobFinishedNotify")
)
if mibBuilder.loadTexts:
    csubJobNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    csubJobNotifGroup.setDescription("This group contains notifications indicating events relating to subscriber session jobs.")

csubAggStatsNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 2, 2, 12)
)
csubAggStatsNotifGroup.setObjects(
      *(("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionRisingNotif"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionFallingNotif"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionDeltaPercentFallingThreshNotif"))
)
if mibBuilder.loadTexts:
    csubAggStatsNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    csubAggStatsNotifGroup.setDescription("This group contains notifications indicating events relating to subscriber session aggregation stats.")


# Agent capabilities


# Module compliance

ciscoSubscriberSessionR1Compliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 2, 1, 1)
)
ciscoSubscriberSessionR1Compliance.setObjects(
      *(("CISCO-SUBSCRIBER-SESSION-MIB", "csubSessionGroup"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsGroup"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobGroup"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobMatchParamsGroup"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobQueryParamsGroup"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobNotifGroup"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsCurrGroup"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsIntGroup"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsDayGroup"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubJobQueueGroup"))
)
if mibBuilder.loadTexts:
    ciscoSubscriberSessionR1Compliance.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoSubscriberSessionR1Compliance.setDescription("This compliance state specifies the minimal requirements an implementation must meet in order to claim full compliance with the definition of the CISCO-SUSBCRIBER-SESSION-MIB.")

ciscoSubscriberSessionR2Compliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 786, 2, 1, 2)
)
ciscoSubscriberSessionR2Compliance.setObjects(
      *(("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsThreshGroup"),
        ("CISCO-SUBSCRIBER-SESSION-MIB", "csubAggStatsNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoSubscriberSessionR2Compliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSubscriberSessionR2Compliance.setDescription("This compliance state specifies the new table called csubAggStatsThreshEntry")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SUBSCRIBER-SESSION-MIB",
    **{"SubscriberJobIdentifier": SubscriberJobIdentifier,
       "SubscriberJobIdentifierOrZero": SubscriberJobIdentifierOrZero,
       "ciscoSubscriberSessionMIB": ciscoSubscriberSessionMIB,
       "ciscoSubscriberSessionMIBNotifs": ciscoSubscriberSessionMIBNotifs,
       "csubJobFinishedNotify": csubJobFinishedNotify,
       "csubSessionRisingNotif": csubSessionRisingNotif,
       "csubSessionFallingNotif": csubSessionFallingNotif,
       "csubSessionDeltaPercentFallingThreshNotif": csubSessionDeltaPercentFallingThreshNotif,
       "ciscoSubscriberSessionMIBObjects": ciscoSubscriberSessionMIBObjects,
       "csubSession": csubSession,
       "csubSessionTable": csubSessionTable,
       "csubSessionEntry": csubSessionEntry,
       "csubSessionType": csubSessionType,
       "csubSessionIpAddrAssignment": csubSessionIpAddrAssignment,
       "csubSessionState": csubSessionState,
       "csubSessionAuthenticated": csubSessionAuthenticated,
       "csubSessionRedundancyMode": csubSessionRedundancyMode,
       "csubSessionCreationTime": csubSessionCreationTime,
       "csubSessionDerivedCfg": csubSessionDerivedCfg,
       "csubSessionAvailableIdentities": csubSessionAvailableIdentities,
       "csubSessionSubscriberLabel": csubSessionSubscriberLabel,
       "csubSessionMacAddress": csubSessionMacAddress,
       "csubSessionNativeVrf": csubSessionNativeVrf,
       "csubSessionNativeIpAddrType": csubSessionNativeIpAddrType,
       "csubSessionNativeIpAddr": csubSessionNativeIpAddr,
       "csubSessionNativeIpMask": csubSessionNativeIpMask,
       "csubSessionDomainVrf": csubSessionDomainVrf,
       "csubSessionDomainIpAddrType": csubSessionDomainIpAddrType,
       "csubSessionDomainIpAddr": csubSessionDomainIpAddr,
       "csubSessionDomainIpMask": csubSessionDomainIpMask,
       "csubSessionPbhk": csubSessionPbhk,
       "csubSessionRemoteId": csubSessionRemoteId,
       "csubSessionCircuitId": csubSessionCircuitId,
       "csubSessionNasPort": csubSessionNasPort,
       "csubSessionDomain": csubSessionDomain,
       "csubSessionUsername": csubSessionUsername,
       "csubSessionAcctSessionId": csubSessionAcctSessionId,
       "csubSessionDnis": csubSessionDnis,
       "csubSessionMedia": csubSessionMedia,
       "csubSessionMlpNegotiated": csubSessionMlpNegotiated,
       "csubSessionProtocol": csubSessionProtocol,
       "csubSessionDhcpClass": csubSessionDhcpClass,
       "csubSessionTunnelName": csubSessionTunnelName,
       "csubSessionLocationIdentifier": csubSessionLocationIdentifier,
       "csubSessionServiceIdentifier": csubSessionServiceIdentifier,
       "csubSessionLastChanged": csubSessionLastChanged,
       "csubSessionNativeIpAddrType2": csubSessionNativeIpAddrType2,
       "csubSessionNativeIpAddr2": csubSessionNativeIpAddr2,
       "csubSessionNativeIpMask2": csubSessionNativeIpMask2,
       "csubSessionByTypeTable": csubSessionByTypeTable,
       "csubSessionByTypeEntry": csubSessionByTypeEntry,
       "csubSessionByType": csubSessionByType,
       "csubSessionIfIndex": csubSessionIfIndex,
       "csubAggStats": csubAggStats,
       "csubAggStatsTable": csubAggStatsTable,
       "csubAggStatsEntry": csubAggStatsEntry,
       "csubAggStatsPointType": csubAggStatsPointType,
       "csubAggStatsPoint": csubAggStatsPoint,
       "csubAggStatsSessionType": csubAggStatsSessionType,
       "csubAggStatsPendingSessions": csubAggStatsPendingSessions,
       "csubAggStatsUpSessions": csubAggStatsUpSessions,
       "csubAggStatsAuthSessions": csubAggStatsAuthSessions,
       "csubAggStatsUnAuthSessions": csubAggStatsUnAuthSessions,
       "csubAggStatsLightWeightSessions": csubAggStatsLightWeightSessions,
       "csubAggStatsRedSessions": csubAggStatsRedSessions,
       "csubAggStatsHighUpSessions": csubAggStatsHighUpSessions,
       "csubAggStatsAvgSessionUptime": csubAggStatsAvgSessionUptime,
       "csubAggStatsAvgSessionRPM": csubAggStatsAvgSessionRPM,
       "csubAggStatsAvgSessionRPH": csubAggStatsAvgSessionRPH,
       "csubAggStatsThrottleEngagements": csubAggStatsThrottleEngagements,
       "csubAggStatsTotalCreatedSessions": csubAggStatsTotalCreatedSessions,
       "csubAggStatsTotalFailedSessions": csubAggStatsTotalFailedSessions,
       "csubAggStatsTotalUpSessions": csubAggStatsTotalUpSessions,
       "csubAggStatsTotalAuthSessions": csubAggStatsTotalAuthSessions,
       "csubAggStatsTotalDiscSessions": csubAggStatsTotalDiscSessions,
       "csubAggStatsTotalLightWeightSessions": csubAggStatsTotalLightWeightSessions,
       "csubAggStatsTotalFlowsUp": csubAggStatsTotalFlowsUp,
       "csubAggStatsDayCreatedSessions": csubAggStatsDayCreatedSessions,
       "csubAggStatsDayFailedSessions": csubAggStatsDayFailedSessions,
       "csubAggStatsDayUpSessions": csubAggStatsDayUpSessions,
       "csubAggStatsDayAuthSessions": csubAggStatsDayAuthSessions,
       "csubAggStatsDayDiscSessions": csubAggStatsDayDiscSessions,
       "csubAggStatsCurrTimeElapsed": csubAggStatsCurrTimeElapsed,
       "csubAggStatsCurrValidIntervals": csubAggStatsCurrValidIntervals,
       "csubAggStatsCurrInvalidIntervals": csubAggStatsCurrInvalidIntervals,
       "csubAggStatsCurrFlowsUp": csubAggStatsCurrFlowsUp,
       "csubAggStatsCurrCreatedSessions": csubAggStatsCurrCreatedSessions,
       "csubAggStatsCurrFailedSessions": csubAggStatsCurrFailedSessions,
       "csubAggStatsCurrUpSessions": csubAggStatsCurrUpSessions,
       "csubAggStatsCurrAuthSessions": csubAggStatsCurrAuthSessions,
       "csubAggStatsCurrDiscSessions": csubAggStatsCurrDiscSessions,
       "csubAggStatsDiscontinuityTime": csubAggStatsDiscontinuityTime,
       "csubAggStatsIntTable": csubAggStatsIntTable,
       "csubAggStatsIntEntry": csubAggStatsIntEntry,
       "csubAggStatsIntNumber": csubAggStatsIntNumber,
       "csubAggStatsIntValid": csubAggStatsIntValid,
       "csubAggStatsIntCreatedSessions": csubAggStatsIntCreatedSessions,
       "csubAggStatsIntFailedSessions": csubAggStatsIntFailedSessions,
       "csubAggStatsIntUpSessions": csubAggStatsIntUpSessions,
       "csubAggStatsIntAuthSessions": csubAggStatsIntAuthSessions,
       "csubAggStatsIntDiscSessions": csubAggStatsIntDiscSessions,
       "csubAggStatsThreshTable": csubAggStatsThreshTable,
       "csubAggStatsThreshEntry": csubAggStatsThreshEntry,
       "csubSessionRisingThresh": csubSessionRisingThresh,
       "csubSessionFallingThresh": csubSessionFallingThresh,
       "csubSessionDeltaPercentFallingThresh": csubSessionDeltaPercentFallingThresh,
       "csubSessionThreshEvalInterval": csubSessionThreshEvalInterval,
       "csubJob": csubJob,
       "csubJobFinishedNotifyEnable": csubJobFinishedNotifyEnable,
       "csubJobIndexedAttributes": csubJobIndexedAttributes,
       "csubJobIdNext": csubJobIdNext,
       "csubJobMaxNumber": csubJobMaxNumber,
       "csubJobMaxLife": csubJobMaxLife,
       "csubJobCount": csubJobCount,
       "csubJobTable": csubJobTable,
       "csubJobEntry": csubJobEntry,
       "csubJobId": csubJobId,
       "csubJobStatus": csubJobStatus,
       "csubJobStorage": csubJobStorage,
       "csubJobType": csubJobType,
       "csubJobControl": csubJobControl,
       "csubJobState": csubJobState,
       "csubJobStartedTime": csubJobStartedTime,
       "csubJobFinishedTime": csubJobFinishedTime,
       "csubJobFinishedReason": csubJobFinishedReason,
       "csubJobMatchParamsTable": csubJobMatchParamsTable,
       "csubJobMatchParamsEntry": csubJobMatchParamsEntry,
       "csubJobMatchIdentities": csubJobMatchIdentities,
       "csubJobMatchOtherParams": csubJobMatchOtherParams,
       "csubJobMatchSubscriberLabel": csubJobMatchSubscriberLabel,
       "csubJobMatchMacAddress": csubJobMatchMacAddress,
       "csubJobMatchNativeVrf": csubJobMatchNativeVrf,
       "csubJobMatchNativeIpAddrType": csubJobMatchNativeIpAddrType,
       "csubJobMatchNativeIpAddr": csubJobMatchNativeIpAddr,
       "csubJobMatchNativeIpMask": csubJobMatchNativeIpMask,
       "csubJobMatchDomainVrf": csubJobMatchDomainVrf,
       "csubJobMatchDomainIpAddrType": csubJobMatchDomainIpAddrType,
       "csubJobMatchDomainIpAddr": csubJobMatchDomainIpAddr,
       "csubJobMatchDomainIpMask": csubJobMatchDomainIpMask,
       "csubJobMatchPbhk": csubJobMatchPbhk,
       "csubJobMatchRemoteId": csubJobMatchRemoteId,
       "csubJobMatchCircuitId": csubJobMatchCircuitId,
       "csubJobMatchNasPort": csubJobMatchNasPort,
       "csubJobMatchDomain": csubJobMatchDomain,
       "csubJobMatchUsername": csubJobMatchUsername,
       "csubJobMatchAcctSessionId": csubJobMatchAcctSessionId,
       "csubJobMatchDnis": csubJobMatchDnis,
       "csubJobMatchMedia": csubJobMatchMedia,
       "csubJobMatchMlpNegotiated": csubJobMatchMlpNegotiated,
       "csubJobMatchProtocol": csubJobMatchProtocol,
       "csubJobMatchServiceName": csubJobMatchServiceName,
       "csubJobMatchDhcpClass": csubJobMatchDhcpClass,
       "csubJobMatchTunnelName": csubJobMatchTunnelName,
       "csubJobMatchDanglingDuration": csubJobMatchDanglingDuration,
       "csubJobMatchState": csubJobMatchState,
       "csubJobMatchAuthenticated": csubJobMatchAuthenticated,
       "csubJobMatchRedundancyMode": csubJobMatchRedundancyMode,
       "csubJobQueryParamsTable": csubJobQueryParamsTable,
       "csubJobQueryParamsEntry": csubJobQueryParamsEntry,
       "csubJobQuerySortKey1": csubJobQuerySortKey1,
       "csubJobQuerySortKey2": csubJobQuerySortKey2,
       "csubJobQuerySortKey3": csubJobQuerySortKey3,
       "csubJobQueryResultingReportSize": csubJobQueryResultingReportSize,
       "csubJobQueueTable": csubJobQueueTable,
       "csubJobQueueEntry": csubJobQueueEntry,
       "csubJobQueueNumber": csubJobQueueNumber,
       "csubJobQueueJobId": csubJobQueueJobId,
       "csubJobReportTable": csubJobReportTable,
       "csubJobReportEntry": csubJobReportEntry,
       "csubJobReportId": csubJobReportId,
       "csubJobReportSession": csubJobReportSession,
       "csubAggThresh": csubAggThresh,
       "csubAggStatsThreshNotifEnable": csubAggStatsThreshNotifEnable,
       "ciscoSubscriberSessionMIBConform": ciscoSubscriberSessionMIBConform,
       "ciscoSubscriberSessionMIBCompliances": ciscoSubscriberSessionMIBCompliances,
       "ciscoSubscriberSessionR1Compliance": ciscoSubscriberSessionR1Compliance,
       "ciscoSubscriberSessionR2Compliance": ciscoSubscriberSessionR2Compliance,
       "ciscoSubscriberSessionMIBGroups": ciscoSubscriberSessionMIBGroups,
       "csubSessionGroup": csubSessionGroup,
       "csubAggStatsGroup": csubAggStatsGroup,
       "csubAggStatsCurrGroup": csubAggStatsCurrGroup,
       "csubAggStatsIntGroup": csubAggStatsIntGroup,
       "csubAggStatsDayGroup": csubAggStatsDayGroup,
       "csubJobGroup": csubJobGroup,
       "csubJobMatchParamsGroup": csubJobMatchParamsGroup,
       "csubJobQueryParamsGroup": csubJobQueryParamsGroup,
       "csubJobQueueGroup": csubJobQueueGroup,
       "csubJobNotifGroup": csubJobNotifGroup,
       "csubAggStatsThreshGroup": csubAggStatsThreshGroup,
       "csubAggStatsNotifGroup": csubAggStatsNotifGroup}
)
