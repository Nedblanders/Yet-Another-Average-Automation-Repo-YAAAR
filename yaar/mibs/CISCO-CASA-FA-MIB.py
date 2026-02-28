# SNMP MIB module (CISCO-CASA-FA-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CASA-FA-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:08:47 2026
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

(CiscoIpProtocol,
 CiscoPort) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoIpProtocol",
    "CiscoPort")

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
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoCasaFaMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 115)
)
if mibBuilder.loadTexts:
    ciscoCasaFaMIB.setRevisions(
        ("2002-09-18 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoCasaFaMIB.setLastUpdated("200209180000Z")
if mibBuilder.loadTexts:
    ciscoCasaFaMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCasaFaMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-casa@cisco.com")
if mibBuilder.loadTexts:
    ciscoCasaFaMIB.setDescription("This MIB module in conjunction with the CISCO-CASA-MIB, defines the SNMP management information base for managing the Cisco Appliance Services Architecture (CASA) Forwarding Agent. The following is a set of definitions used in the rest of the MIB. CASA is a protocol allowing software entities (called Appliances, examples are web caches, firewalls, load balancers) to control the behavior of network hardware devices (called Forwarding Agents, examples are switches or routers) by providing a set of rules used to handle network traffic. A Network Appliance (referred to as an Appliance) is any subsystem whose purpose is to provide a specific additional value-added service to the network device, and could be implemented as a standalone box, a line card or processor card, or a software subsystem. Examples of Network Appliances would include Load Balancers, WebCaches, and Firewalls. An Appliance tells Fowarding Agents how to handle packets based on their source and destination IP addresses and ports, and IP protocol fields. This set of information is called an Affinity. A Service Manager is an Appliance that requests packet flows from Forwarding Agents through CASA. A Real Server is a physical computing engine or part of that physical computing engine that offers one or more application services to a set of clients in the network. A packet flow is a TCP connection or a sequence of UDP packets between a client and a specific Real Server, pertaining to a specific application. Flows are represented by entries in the affinity cache tables. The Service Manager requests packet flows from Forwarding Agents by sending Affinities which contains wildcards on some of the Affinity fields. Affinities that contain wildcards in some of the fields are called Wildcard Affinities. The Service Manager may send the Forwarding Agent an Affinity containing explicit values for each of the fields. These Affinities are called Fixed Affinities. Typically Wildcard Affinities are used to instruct the Forwarding Agent to send packets received by the Forwarding Agent, which match the Wildcard Affinity, to the Service Manager. When the Service Manager receives the matching packet, the Service Manager typically will send the Forwarding Agent a Fixed Affinity. The Forwarding Agent uses Fixed Affinities to match packets coming from the network, execute any processing required on that packet, and forward that packet to a destination IP address (designated in the Fixed Affinity) called the Dispatch Address. When an IP packet arrives at the Forwarding Agent, the Forwarding Agent attempts to match the packet with the Fixed Affinities in the Fixed Affinity cache. If there is no match, an attempt is made to match the packet with the list of Wildcard Affinities. If there is no match the packet is routed normally. If there is a match with a Wildcard Affinity, the Forwarding Agent sends the packet to the Service Manager who will send the Forwarding Manager a Fixed Affinity which provides information on how to process IP packets similar to the one received by the Forwarding Agent. Processing of such packets may include sending the packet to the Service Manager. Such packets are called Interest Packets. Alternatively a Tickle Packet may be sent to the Service Manager which is an indication that a matched packet has been received by the Forwarding Agent. Reference: [1] Cisco Appliance Services Architecture (CASA) document. [2] CISCO-CASA-MIB. Diagram showing Forwarding Agents, Service Manager, Real Server and clients. ______ ______ ______ (Real ) (Real ) (Real ) (Server) (Server) (Server) (______) (______) (______) | | | +---------------+ | | | |Service Manager|-+----------+--------------+ | +---------------+ | | | | | ++---------+ ++---------+ ++---------+ | F. Agent | | F. Agent | | F. Agent | +----------+ +----------+ +----------+ | | | ___|_________________|______________|__ ( ) ( N E T W O R K ) (_______________________________________)")


# Types definitions


# TEXTUAL-CONVENTIONS



class CasaWildcardAffIndex(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(32, 32),
    )
    fixed_length = 32

    if mibBuilder.loadTexts:
        description = "This is unique identifier for a Wildcard Affinity."


class CasaInterestPacketSpecification(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(16, 16),
    )
    fixed_length = 16

    if mibBuilder.loadTexts:
        description = "This enumerates the possible combinations of criteria for which a packet is considered interesting. A packet matching the specified combination of the following criteria is sent to the device specified by ccfaWildcardAffInterestAddr and ccfaWildcardAffInterestPort. The criteria enumeration follows: intFin - A packet which has the FIN bit set in the control bits of the TCP header [1]. intSyn - A packet which has the SYN bit set in the control bits of the TCP header [1]. intRst - A packet which has the RST bit set in the control bits of the TCP header [1]. intPsh - A packet which has the PSH bit set in the control bits of the TCP header [1]. intAck - A packet which has the ACK bit set in the control bits of the TCP header [1]. intUrg - A packet which has the URG bit set in the control bits of the TCP header [1]. intData - For a TCP/IP flow, this is a packet which contains payload data, i.e. a packet which is not associated with TCP connection establishment, termination or some other session control packet. For a UDP flow, this corresponds to all packets. intFirstData - For a TCP/IP flow, this corresponds to the first non control packet. For a UDP flow, this corresponds to the first packet on the flow. intFrag - Fragmented packets which match IP src and dest IP address of the Fixed Affinity. intAllPackets - All packets. These are encoded in an octet string in the order listed above, such that intFin is the least significant byte of the octet string. Reference: [1] Transmission Control Protocol. J. Postel. RFC793"


# MIB Managed Objects in the order of their OIDs

_CiscoCasaFaMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCasaFaMIBObjects = _CiscoCasaFaMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1)
)
_CcfaGlobal_ObjectIdentity = ObjectIdentity
ccfaGlobal = _CcfaGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 1)
)
_CcfaStats_ObjectIdentity = ObjectIdentity
ccfaStats = _CcfaStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 2)
)
_CcfaWildcardAff_ObjectIdentity = ObjectIdentity
ccfaWildcardAff = _CcfaWildcardAff_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3)
)
_CcfaWildcardAffTotalBytes_Type = Counter32
_CcfaWildcardAffTotalBytes_Object = MibScalar
ccfaWildcardAffTotalBytes = _CcfaWildcardAffTotalBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 1),
    _CcfaWildcardAffTotalBytes_Type()
)
ccfaWildcardAffTotalBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaWildcardAffTotalBytes.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildcardAffTotalBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    ccfaWildcardAffTotalBytes.setDescription("Number of bytes of data for all the packets which matched any Wildcard Affinity.")
_CcfaWildcardAffHCTotalBytes_Type = Counter64
_CcfaWildcardAffHCTotalBytes_Object = MibScalar
ccfaWildcardAffHCTotalBytes = _CcfaWildcardAffHCTotalBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 2),
    _CcfaWildcardAffHCTotalBytes_Type()
)
ccfaWildcardAffHCTotalBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaWildcardAffHCTotalBytes.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildcardAffHCTotalBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    ccfaWildcardAffHCTotalBytes.setDescription("Number of bytes of data for all the packets which matched any Wildcard Affinity. This object is a 64-bit version of ccfaWildcardAffTotalBytes.")
_CcfaWildcardAffTotalPackets_Type = Counter32
_CcfaWildcardAffTotalPackets_Object = MibScalar
ccfaWildcardAffTotalPackets = _CcfaWildcardAffTotalPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 3),
    _CcfaWildcardAffTotalPackets_Type()
)
ccfaWildcardAffTotalPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaWildcardAffTotalPackets.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildcardAffTotalPackets.setUnits("packets")
if mibBuilder.loadTexts:
    ccfaWildcardAffTotalPackets.setDescription("Number of packets that matched any Wildcard Affinity.")
_CcfaWildcardAffNumOf_Type = Gauge32
_CcfaWildcardAffNumOf_Object = MibScalar
ccfaWildcardAffNumOf = _CcfaWildcardAffNumOf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 4),
    _CcfaWildcardAffNumOf_Type()
)
ccfaWildcardAffNumOf.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaWildcardAffNumOf.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildcardAffNumOf.setUnits("affinities")
if mibBuilder.loadTexts:
    ccfaWildcardAffNumOf.setDescription("This is the number of Wildcard Affinities for which this Forwarding Agent is actively using for handling TCP and UDP packets. This is the number of entries in ccfaWildcardAffTable.")


class _CcfaWildcardAffNotifEnabled_Type(TruthValue):
    """Custom type ccfaWildcardAffNotifEnabled based on TruthValue"""
    defaultValue = 2


_CcfaWildcardAffNotifEnabled_Type.__name__ = "TruthValue"
_CcfaWildcardAffNotifEnabled_Object = MibScalar
ccfaWildcardAffNotifEnabled = _CcfaWildcardAffNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 5),
    _CcfaWildcardAffNotifEnabled_Type()
)
ccfaWildcardAffNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccfaWildcardAffNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildcardAffNotifEnabled.setDescription("true indicates that ciscoCasaFaWildcardAffCreated and ciscoCasaFaWildcardAffDeleted notification generation is enabled. false indicates that ciscoCasaFaWildcardAffCreated and ciscoCasaFaWildcardAffDeleted notification generation is disabled.")
_CcfaWildcardAffTable_Object = MibTable
ccfaWildcardAffTable = _CcfaWildcardAffTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 6)
)
if mibBuilder.loadTexts:
    ccfaWildcardAffTable.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildcardAffTable.setDescription("List of Wildcard Affinity entries, which contain stats on each Wildcard Affinity supported by the Forwarding Agent. This is a dynamic table. Entries are created when the Service Manager sends Wildcard Affinities to this Forwarding Agent, and deleted upon instruction from the Service Manager.")
_CcfaWildcardAffEntry_Object = MibTableRow
ccfaWildcardAffEntry = _CcfaWildcardAffEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 6, 1)
)
ccfaWildcardAffEntry.setIndexNames(
    (0, "CISCO-CASA-FA-MIB", "ccfaWildcardAffIndex"),
)
if mibBuilder.loadTexts:
    ccfaWildcardAffEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildcardAffEntry.setDescription("A list of Wildcard Affinity entities. Entries are added to this table dynamically by the subagent when Wildcard Affinities are received on the multicast IP address (see cCasaMulticastAddress in the CISCO-CASA-MIB) for which this Forwarding Agent is listening.")
_CcfaWildcardAffIndex_Type = CasaWildcardAffIndex
_CcfaWildcardAffIndex_Object = MibTableColumn
ccfaWildcardAffIndex = _CcfaWildcardAffIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 6, 1, 1),
    _CcfaWildcardAffIndex_Type()
)
ccfaWildcardAffIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccfaWildcardAffIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildcardAffIndex.setDescription("The value of this index uniquely identifies this Wildcard Affinity from others in the table.")
_CcfaWildcardAffSourceAddr_Type = IpAddress
_CcfaWildcardAffSourceAddr_Object = MibTableColumn
ccfaWildcardAffSourceAddr = _CcfaWildcardAffSourceAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 6, 1, 2),
    _CcfaWildcardAffSourceAddr_Type()
)
ccfaWildcardAffSourceAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaWildcardAffSourceAddr.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildcardAffSourceAddr.setDescription("The value used to compare the source IP address of the TCP and UDP packets. When the comparison is done, ccfaWildcardAffSourceMask is used as the mask on this object.")
_CcfaWildcardAffDestinationAddr_Type = IpAddress
_CcfaWildcardAffDestinationAddr_Object = MibTableColumn
ccfaWildcardAffDestinationAddr = _CcfaWildcardAffDestinationAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 6, 1, 3),
    _CcfaWildcardAffDestinationAddr_Type()
)
ccfaWildcardAffDestinationAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaWildcardAffDestinationAddr.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildcardAffDestinationAddr.setDescription("The value used to compare the destination IP address of the TCP and UDP packets. When the comparison is done, ccfaWildcardAffDestinationMask is used as the mask on this object.")
_CcfaWildcardAffSourcePort_Type = CiscoPort
_CcfaWildcardAffSourcePort_Object = MibTableColumn
ccfaWildcardAffSourcePort = _CcfaWildcardAffSourcePort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 6, 1, 4),
    _CcfaWildcardAffSourcePort_Type()
)
ccfaWildcardAffSourcePort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaWildcardAffSourcePort.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildcardAffSourcePort.setDescription("The value used to compare the source port of the TCP and UDP packets. A value of 0 means all port numbers will match.")
_CcfaWildcardAffDestinationPort_Type = CiscoPort
_CcfaWildcardAffDestinationPort_Object = MibTableColumn
ccfaWildcardAffDestinationPort = _CcfaWildcardAffDestinationPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 6, 1, 5),
    _CcfaWildcardAffDestinationPort_Type()
)
ccfaWildcardAffDestinationPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaWildcardAffDestinationPort.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildcardAffDestinationPort.setDescription("The value used to compare the destination port of the TCP and UDP packets. A value of 0 means all port numbers will match.")
_CcfaWildcardAffProtocol_Type = CiscoIpProtocol
_CcfaWildcardAffProtocol_Object = MibTableColumn
ccfaWildcardAffProtocol = _CcfaWildcardAffProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 6, 1, 6),
    _CcfaWildcardAffProtocol_Type()
)
ccfaWildcardAffProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaWildcardAffProtocol.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildcardAffProtocol.setDescription("The value used to compare the IP Protocol field of the TCP and UDP packets. A value of 0 means all protocol numbers will match.")
_CcfaWildcardAffFragment_Type = TruthValue
_CcfaWildcardAffFragment_Object = MibTableColumn
ccfaWildcardAffFragment = _CcfaWildcardAffFragment_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 6, 1, 7),
    _CcfaWildcardAffFragment_Type()
)
ccfaWildcardAffFragment.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaWildcardAffFragment.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildcardAffFragment.setDescription("True indicates that fragments are to be sent to the Service Manager, false indicates that fragments are compared against fields in this Wildcard Affinity for a possible match in which case the fragment is sent to the Service Manager.")
_CcfaWildcardAffSourceMask_Type = IpAddress
_CcfaWildcardAffSourceMask_Object = MibTableColumn
ccfaWildcardAffSourceMask = _CcfaWildcardAffSourceMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 6, 1, 8),
    _CcfaWildcardAffSourceMask_Type()
)
ccfaWildcardAffSourceMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaWildcardAffSourceMask.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildcardAffSourceMask.setDescription("The IP mask indicating which bits in the ccfaWildcardAffSourceAddr are relevant. For each set bit in this mask, the corresponding bits in ccfaWildcardAffSourceAddr and the source IP address of the received packet must be equal in order to match this Wildcard Affinity.")
_CcfaWildcardAffDestinationMask_Type = IpAddress
_CcfaWildcardAffDestinationMask_Object = MibTableColumn
ccfaWildcardAffDestinationMask = _CcfaWildcardAffDestinationMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 6, 1, 9),
    _CcfaWildcardAffDestinationMask_Type()
)
ccfaWildcardAffDestinationMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaWildcardAffDestinationMask.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildcardAffDestinationMask.setDescription("The IP mask indicating which bits in the ccfaWildcardAffDestinationAddr are relevant. For each set bit in this mask, the corresponding bits in ccfaWildcardAffDestinationAddr and the destination IP address of the received packet must be equal in order to match this Wildcard Affinity.")
_CcfaWildcardAffSvcManagerAddr_Type = IpAddress
_CcfaWildcardAffSvcManagerAddr_Object = MibTableColumn
ccfaWildcardAffSvcManagerAddr = _CcfaWildcardAffSvcManagerAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 6, 1, 10),
    _CcfaWildcardAffSvcManagerAddr_Type()
)
ccfaWildcardAffSvcManagerAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaWildcardAffSvcManagerAddr.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildcardAffSvcManagerAddr.setDescription("CASA Service Manager IP address to which packets matching this Wildcard Affinity are forwarded.")
_CcfaWildcardAffSvcManagerPort_Type = CiscoPort
_CcfaWildcardAffSvcManagerPort_Object = MibTableColumn
ccfaWildcardAffSvcManagerPort = _CcfaWildcardAffSvcManagerPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 6, 1, 11),
    _CcfaWildcardAffSvcManagerPort_Type()
)
ccfaWildcardAffSvcManagerPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaWildcardAffSvcManagerPort.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildcardAffSvcManagerPort.setDescription("The Service Manager port to which packets matching this Wildcard Affinity are fowarded.")
_CcfaWildcardAffBytes_Type = Counter32
_CcfaWildcardAffBytes_Object = MibTableColumn
ccfaWildcardAffBytes = _CcfaWildcardAffBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 6, 1, 12),
    _CcfaWildcardAffBytes_Type()
)
ccfaWildcardAffBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaWildcardAffBytes.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildcardAffBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    ccfaWildcardAffBytes.setDescription("Number of bytes in packets which matched this Wildcard Affinity or any Fixed Affinity associated with this Wildcard Affinity, that were forwarded to the destination IP address.")
_CcfaWildcardAffHCBytes_Type = Counter64
_CcfaWildcardAffHCBytes_Object = MibTableColumn
ccfaWildcardAffHCBytes = _CcfaWildcardAffHCBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 6, 1, 13),
    _CcfaWildcardAffHCBytes_Type()
)
ccfaWildcardAffHCBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaWildcardAffHCBytes.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildcardAffHCBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    ccfaWildcardAffHCBytes.setDescription("Number of bytes in packets which matched this Wildcard Affinity or any Fixed Affinity associated with this Wildcard Affinity, that were forwarded to the destination IP address. This object is a 64-bit version of ccfaWildcardAffBytes.")
_CcfaWildcardAffPackets_Type = Counter32
_CcfaWildcardAffPackets_Object = MibTableColumn
ccfaWildcardAffPackets = _CcfaWildcardAffPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 6, 1, 14),
    _CcfaWildcardAffPackets_Type()
)
ccfaWildcardAffPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaWildcardAffPackets.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildcardAffPackets.setUnits("packets")
if mibBuilder.loadTexts:
    ccfaWildcardAffPackets.setDescription("Number of packets which matched this Wildcard Affinity or any Fixed Affinity associated with this Wildcard Affinity, that were forwarded to the destination IP address.")
_CcfaWildcardAffHCPackets_Type = Counter64
_CcfaWildcardAffHCPackets_Object = MibTableColumn
ccfaWildcardAffHCPackets = _CcfaWildcardAffHCPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 6, 1, 15),
    _CcfaWildcardAffHCPackets_Type()
)
ccfaWildcardAffHCPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaWildcardAffHCPackets.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildcardAffHCPackets.setUnits("packets")
if mibBuilder.loadTexts:
    ccfaWildcardAffHCPackets.setDescription("Number of packets which matched this Wildcard Affinity or any Fixed Affinity associated with this Wildcard Affinity, that were forwarded to the destination IP address. This object is a 64-bit version of ccfaWildcardAffPackets.")
_CcfaWildcardAffFlows_Type = Gauge32
_CcfaWildcardAffFlows_Object = MibTableColumn
ccfaWildcardAffFlows = _CcfaWildcardAffFlows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 6, 1, 16),
    _CcfaWildcardAffFlows_Type()
)
ccfaWildcardAffFlows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaWildcardAffFlows.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildcardAffFlows.setUnits("affinities")
if mibBuilder.loadTexts:
    ccfaWildcardAffFlows.setDescription("From a logical point of view, this is the number of TCP/UDP flows resulting from packets received which matched this Wildcard Affinity. A flow is a sequence of IP packets from a specific client to a specific real server going through this Forwarding Agent. Literally this is the current number of Fixed Affinity entries in the Fixed Affinity cache, that were put there as a result of packets matching this Wildcard Affinity.")
_CcfaWildcardAffInsertTime_Type = DateAndTime
_CcfaWildcardAffInsertTime_Object = MibTableColumn
ccfaWildcardAffInsertTime = _CcfaWildcardAffInsertTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 6, 1, 17),
    _CcfaWildcardAffInsertTime_Type()
)
ccfaWildcardAffInsertTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaWildcardAffInsertTime.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildcardAffInsertTime.setDescription("Date and time when this Wildcard Affinity was inserted into this table.")
_CcfaWildcardAffInterestTimeouts_Type = Counter32
_CcfaWildcardAffInterestTimeouts_Object = MibTableColumn
ccfaWildcardAffInterestTimeouts = _CcfaWildcardAffInterestTimeouts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 6, 1, 18),
    _CcfaWildcardAffInterestTimeouts_Type()
)
ccfaWildcardAffInterestTimeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaWildcardAffInterestTimeouts.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildcardAffInterestTimeouts.setDescription("Number of expected Fixed Affinities that were not received from the Service Manager within a period of time from when a Fixed Affinity was requested by this Forwarding Agent.")
_CcfaWildcardAffAdvertiseDestAddr_Type = TruthValue
_CcfaWildcardAffAdvertiseDestAddr_Object = MibTableColumn
ccfaWildcardAffAdvertiseDestAddr = _CcfaWildcardAffAdvertiseDestAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 6, 1, 19),
    _CcfaWildcardAffAdvertiseDestAddr_Type()
)
ccfaWildcardAffAdvertiseDestAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaWildcardAffAdvertiseDestAddr.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildcardAffAdvertiseDestAddr.setDescription("true indicates that the IP address defined by ccfaWildcardAffDestinationAddr is to be advertised by the routing protocol in this Forwarding Agent. false indicates that the IP address is not to be advertised.")
_CcfaWildcardAffInterestAddr_Type = IpAddress
_CcfaWildcardAffInterestAddr_Object = MibTableColumn
ccfaWildcardAffInterestAddr = _CcfaWildcardAffInterestAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 6, 1, 20),
    _CcfaWildcardAffInterestAddr_Type()
)
ccfaWildcardAffInterestAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaWildcardAffInterestAddr.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildcardAffInterestAddr.setDescription("The IP address of the CASA entity to which Interest Packets should be forwarded by this Forwarding Agent.")
_CcfaWildcardAffInterestPort_Type = CiscoPort
_CcfaWildcardAffInterestPort_Object = MibTableColumn
ccfaWildcardAffInterestPort = _CcfaWildcardAffInterestPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 6, 1, 21),
    _CcfaWildcardAffInterestPort_Type()
)
ccfaWildcardAffInterestPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaWildcardAffInterestPort.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildcardAffInterestPort.setDescription("The UDP port of the CASA entity to which Interest Packets should be forwarded by this Forwarding Agent.")
_CcfaWildAffInterestPacketSpec_Type = CasaInterestPacketSpecification
_CcfaWildAffInterestPacketSpec_Object = MibTableColumn
ccfaWildAffInterestPacketSpec = _CcfaWildAffInterestPacketSpec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 6, 1, 22),
    _CcfaWildAffInterestPacketSpec_Type()
)
ccfaWildAffInterestPacketSpec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaWildAffInterestPacketSpec.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildAffInterestPacketSpec.setDescription("The criteria used to identify an Interest Packet. When such a packet is identified, that packet is sent to the entity described by ccfaWildcardAffInterestAddr and ccfaWildcardAffInterestPort.")
_CcfaWildAffInterestTickelSpec_Type = CasaInterestPacketSpecification
_CcfaWildAffInterestTickelSpec_Object = MibTableColumn
ccfaWildAffInterestTickelSpec = _CcfaWildAffInterestTickelSpec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 6, 1, 23),
    _CcfaWildAffInterestTickelSpec_Type()
)
ccfaWildAffInterestTickelSpec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaWildAffInterestTickelSpec.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildAffInterestTickelSpec.setDescription("The criteria used to identify an Interest Packet resulting in a Tickle Packet being sent to the entity described by ccfaWildcardAffInterestAddr and ccfaWildcardAffInterestPort.")
_CcfaWildcardAffDispatch_Type = TruthValue
_CcfaWildcardAffDispatch_Object = MibTableColumn
ccfaWildcardAffDispatch = _CcfaWildcardAffDispatch_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 6, 1, 24),
    _CcfaWildcardAffDispatch_Type()
)
ccfaWildcardAffDispatch.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaWildcardAffDispatch.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildcardAffDispatch.setDescription("true indicates that the MAC address of the IP packet should be modified to that of the dispatch entity who's IP address is given by ccfaWildcardAffDispatchAddr, prior to transmitting the packet on the interface. If ccfaWildcardAffDispatchAddr has value 0.0.0.0 then the Forwarding Agent will discard the packet. false indicates that the MAC address is not to be translated.")
_CcfaWildcardAffDispatchAddr_Type = IpAddress
_CcfaWildcardAffDispatchAddr_Object = MibTableColumn
ccfaWildcardAffDispatchAddr = _CcfaWildcardAffDispatchAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 6, 1, 25),
    _CcfaWildcardAffDispatchAddr_Type()
)
ccfaWildcardAffDispatchAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaWildcardAffDispatchAddr.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildcardAffDispatchAddr.setDescription("The IP address of the dispatch entity for packets matching Fixed Affinities derived from this Wildcard Affinity.")
_CcfaWildcardAffHiWtrMark_Type = Unsigned32
_CcfaWildcardAffHiWtrMark_Object = MibScalar
ccfaWildcardAffHiWtrMark = _CcfaWildcardAffHiWtrMark_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 7),
    _CcfaWildcardAffHiWtrMark_Type()
)
ccfaWildcardAffHiWtrMark.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccfaWildcardAffHiWtrMark.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildcardAffHiWtrMark.setUnits("affinities")
if mibBuilder.loadTexts:
    ccfaWildcardAffHiWtrMark.setDescription("This is the maximum number of Wildcard Affinities (high water mark) concurrently held in the Wildcard Affinity cache since last time cCasaState transitioned to cCasaEnabled or since this object was reset. Resetting this object is achieved by setting this object to 0. Attempting to set this object to any other value will result in a wrongValue error.")
_CcfaWildAffCacheHiWtrMarkReset_Type = TimeStamp
_CcfaWildAffCacheHiWtrMarkReset_Object = MibScalar
ccfaWildAffCacheHiWtrMarkReset = _CcfaWildAffCacheHiWtrMarkReset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 8),
    _CcfaWildAffCacheHiWtrMarkReset_Type()
)
ccfaWildAffCacheHiWtrMarkReset.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaWildAffCacheHiWtrMarkReset.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildAffCacheHiWtrMarkReset.setDescription("This indicates when ccfaWildcardAffHiWtrMark was set to 0.")
_CcfaWildcardAffDenies_Type = Counter32
_CcfaWildcardAffDenies_Object = MibScalar
ccfaWildcardAffDenies = _CcfaWildcardAffDenies_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 9),
    _CcfaWildcardAffDenies_Type()
)
ccfaWildcardAffDenies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaWildcardAffDenies.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildcardAffDenies.setUnits("affinities")
if mibBuilder.loadTexts:
    ccfaWildcardAffDenies.setDescription("This is the number of Wildcard Affinities for which this Forwarding Agent was not able to accept (i.e. denied) because a mandatory action item included with the Wildcard Affinity was not supported by this Forwarding Agent.")
_CcfaWildcardAffDrops_Type = Counter32
_CcfaWildcardAffDrops_Object = MibScalar
ccfaWildcardAffDrops = _CcfaWildcardAffDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 3, 10),
    _CcfaWildcardAffDrops_Type()
)
ccfaWildcardAffDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaWildcardAffDrops.setStatus("current")
if mibBuilder.loadTexts:
    ccfaWildcardAffDrops.setUnits("affinities")
if mibBuilder.loadTexts:
    ccfaWildcardAffDrops.setDescription("This is the number of Wildcard Affinities for which this Forwarding Agent did not process (i.e. dropped). This can happen because of low resource conditions prevailing in the Forwarding Agent, such as low memory.")
_CcfaDispatchStats_ObjectIdentity = ObjectIdentity
ccfaDispatchStats = _CcfaDispatchStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 4)
)
_CcfaDispatchStatsTable_Object = MibTable
ccfaDispatchStatsTable = _CcfaDispatchStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 4, 1)
)
if mibBuilder.loadTexts:
    ccfaDispatchStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    ccfaDispatchStatsTable.setDescription("Table of traffic statistics between this Forwarding Agent and the dispatch IP address. The statistics are gathered by the Forwarding agent and are relative to the Forwarding Agent.")
_CcfaDispatchStatsEntry_Object = MibTableRow
ccfaDispatchStatsEntry = _CcfaDispatchStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 4, 1, 1)
)
ccfaDispatchStatsEntry.setIndexNames(
    (0, "CISCO-CASA-FA-MIB", "ccfaDispatchAddress"),
)
if mibBuilder.loadTexts:
    ccfaDispatchStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccfaDispatchStatsEntry.setDescription("A list of traffic statistics. Entries are added to this table dynamically by the subagent when Fixed Affinities are received from the Appliance indicating a dispatch IP address which is not currently in the table. When there are no Fixed Affinities left which contain ccfaDispatchAddress in the Dispatch Address field, a timer is invoked. The entry is deleted when this timer expires if no new Fixed Affinities are received with the Dispatch Address field equal to ccfaDispatchAddress.")
_CcfaDispatchAddress_Type = IpAddress
_CcfaDispatchAddress_Object = MibTableColumn
ccfaDispatchAddress = _CcfaDispatchAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 4, 1, 1, 1),
    _CcfaDispatchAddress_Type()
)
ccfaDispatchAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccfaDispatchAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccfaDispatchAddress.setDescription("Dispatch Address of the remote entity for which these statistics are related to.")
_CcfaDispatchBytesIn_Type = Counter32
_CcfaDispatchBytesIn_Object = MibTableColumn
ccfaDispatchBytesIn = _CcfaDispatchBytesIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 4, 1, 1, 2),
    _CcfaDispatchBytesIn_Type()
)
ccfaDispatchBytesIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaDispatchBytesIn.setStatus("current")
if mibBuilder.loadTexts:
    ccfaDispatchBytesIn.setUnits("bytes")
if mibBuilder.loadTexts:
    ccfaDispatchBytesIn.setDescription("Number of bytes received by this Fowarding Agent from the Dispatch Address.")
_CcfaDispatchHCBytesIn_Type = Counter64
_CcfaDispatchHCBytesIn_Object = MibTableColumn
ccfaDispatchHCBytesIn = _CcfaDispatchHCBytesIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 4, 1, 1, 3),
    _CcfaDispatchHCBytesIn_Type()
)
ccfaDispatchHCBytesIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaDispatchHCBytesIn.setStatus("current")
if mibBuilder.loadTexts:
    ccfaDispatchHCBytesIn.setUnits("bytes")
if mibBuilder.loadTexts:
    ccfaDispatchHCBytesIn.setDescription("Number of bytes received by this Fowarding Agent from the Dispatch Address. This object is a 64-bit version of ccfaDispatchBytesIn.")
_CcfaDispatchBytesOut_Type = Counter32
_CcfaDispatchBytesOut_Object = MibTableColumn
ccfaDispatchBytesOut = _CcfaDispatchBytesOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 4, 1, 1, 4),
    _CcfaDispatchBytesOut_Type()
)
ccfaDispatchBytesOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaDispatchBytesOut.setStatus("current")
if mibBuilder.loadTexts:
    ccfaDispatchBytesOut.setUnits("bytes")
if mibBuilder.loadTexts:
    ccfaDispatchBytesOut.setDescription("Number of bytes sent by this Fowarding Agent to the Dispatch Address.")
_CcfaDispatchHCBytesOut_Type = Counter64
_CcfaDispatchHCBytesOut_Object = MibTableColumn
ccfaDispatchHCBytesOut = _CcfaDispatchHCBytesOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 4, 1, 1, 5),
    _CcfaDispatchHCBytesOut_Type()
)
ccfaDispatchHCBytesOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaDispatchHCBytesOut.setStatus("current")
if mibBuilder.loadTexts:
    ccfaDispatchHCBytesOut.setUnits("bytes")
if mibBuilder.loadTexts:
    ccfaDispatchHCBytesOut.setDescription("Number of bytes sent by this Fowarding Agent to the Dispatch Address. This object is a 64-bit version of ccfaDispatchBytesOut.")
_CcfaDispatchPacketsIn_Type = Counter32
_CcfaDispatchPacketsIn_Object = MibTableColumn
ccfaDispatchPacketsIn = _CcfaDispatchPacketsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 4, 1, 1, 6),
    _CcfaDispatchPacketsIn_Type()
)
ccfaDispatchPacketsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaDispatchPacketsIn.setStatus("current")
if mibBuilder.loadTexts:
    ccfaDispatchPacketsIn.setUnits("packets")
if mibBuilder.loadTexts:
    ccfaDispatchPacketsIn.setDescription("Packets received by this Fowarding Agent from the Dispatch Address.")
_CcfaDispatchHCPacketsIn_Type = Counter64
_CcfaDispatchHCPacketsIn_Object = MibTableColumn
ccfaDispatchHCPacketsIn = _CcfaDispatchHCPacketsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 4, 1, 1, 7),
    _CcfaDispatchHCPacketsIn_Type()
)
ccfaDispatchHCPacketsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaDispatchHCPacketsIn.setStatus("current")
if mibBuilder.loadTexts:
    ccfaDispatchHCPacketsIn.setUnits("packets")
if mibBuilder.loadTexts:
    ccfaDispatchHCPacketsIn.setDescription("Packets received by this Fowarding Agent from the Dispatch Address. This object is a 64-bit version of ccfaDispatchPacketsIn.")
_CcfaDispatchPacketsOut_Type = Counter32
_CcfaDispatchPacketsOut_Object = MibTableColumn
ccfaDispatchPacketsOut = _CcfaDispatchPacketsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 4, 1, 1, 8),
    _CcfaDispatchPacketsOut_Type()
)
ccfaDispatchPacketsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaDispatchPacketsOut.setStatus("current")
if mibBuilder.loadTexts:
    ccfaDispatchPacketsOut.setUnits("packets")
if mibBuilder.loadTexts:
    ccfaDispatchPacketsOut.setDescription("Packets sent by this Fowarding Agent to the Dispatch Address.")
_CcfaDispatchHCPacketsOut_Type = Counter64
_CcfaDispatchHCPacketsOut_Object = MibTableColumn
ccfaDispatchHCPacketsOut = _CcfaDispatchHCPacketsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 4, 1, 1, 9),
    _CcfaDispatchHCPacketsOut_Type()
)
ccfaDispatchHCPacketsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaDispatchHCPacketsOut.setStatus("current")
if mibBuilder.loadTexts:
    ccfaDispatchHCPacketsOut.setUnits("packets")
if mibBuilder.loadTexts:
    ccfaDispatchHCPacketsOut.setDescription("Packets sent by this Fowarding Agent to the Dispatch Address. This object is a 64-bit version of ccfaDispatchPacketsOut.")
_CcfaDispatchFlows_Type = Gauge32
_CcfaDispatchFlows_Object = MibTableColumn
ccfaDispatchFlows = _CcfaDispatchFlows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 4, 1, 1, 10),
    _CcfaDispatchFlows_Type()
)
ccfaDispatchFlows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaDispatchFlows.setStatus("current")
if mibBuilder.loadTexts:
    ccfaDispatchFlows.setUnits("affinities")
if mibBuilder.loadTexts:
    ccfaDispatchFlows.setDescription("From a logical point of view, this is the number of TCP/UDP flows resulting from packets received which matched any Wildcard Affinity active in this Forwarding Agent. This is current number of Fixed Affinity entries whose destination IP address is equal to ccfaDispatchAddress.")
_CcfaAdvertisedDispatchTable_Object = MibTable
ccfaAdvertisedDispatchTable = _CcfaAdvertisedDispatchTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 4, 2)
)
if mibBuilder.loadTexts:
    ccfaAdvertisedDispatchTable.setStatus("current")
if mibBuilder.loadTexts:
    ccfaAdvertisedDispatchTable.setDescription("This table correlates dispatch addresses with their corresponding advertised address.")
_CcfaAdvertisedDispatchEntry_Object = MibTableRow
ccfaAdvertisedDispatchEntry = _CcfaAdvertisedDispatchEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 4, 2, 1)
)
ccfaAdvertisedDispatchEntry.setIndexNames(
    (0, "CISCO-CASA-FA-MIB", "ccfaAdvertisedAddress"),
)
if mibBuilder.loadTexts:
    ccfaAdvertisedDispatchEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccfaAdvertisedDispatchEntry.setDescription("A list of dispatch addresses for each advertised address. An entry is added to this table by the subagent when the Wildcard Affinity associated with a received Fixed Affinity has ccfaWildcardAffDispatch set to true and the entry is not already in the table. An entry is deleted from this table when all fixed affinities containing the dispatch address for the associated advertised address, time out.")
_CcfaAdvertisedAddress_Type = IpAddress
_CcfaAdvertisedAddress_Object = MibTableColumn
ccfaAdvertisedAddress = _CcfaAdvertisedAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 4, 2, 1, 1),
    _CcfaAdvertisedAddress_Type()
)
ccfaAdvertisedAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccfaAdvertisedAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccfaAdvertisedAddress.setDescription("The advertised IP Address. This corresponds to ccfaWildcardAffDestinationAddr with ccfaWildcardAffAdvertiseDestAddr set to true.")
_CcfaAdvertisedDispatchAddress_Type = IpAddress
_CcfaAdvertisedDispatchAddress_Object = MibTableColumn
ccfaAdvertisedDispatchAddress = _CcfaAdvertisedDispatchAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 1, 4, 2, 1, 2),
    _CcfaAdvertisedDispatchAddress_Type()
)
ccfaAdvertisedDispatchAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccfaAdvertisedDispatchAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccfaAdvertisedDispatchAddress.setDescription("Dispatch Address of the remote entity for which these statistics are related to.")
_CiscoCasaFaMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
ciscoCasaFaMIBNotificationPrefix = _CiscoCasaFaMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 2)
)
_CiscoCasaFaMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoCasaFaMIBNotifications = _CiscoCasaFaMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 2, 0)
)
_CiscoCasaFaMIBConformance_ObjectIdentity = ObjectIdentity
ciscoCasaFaMIBConformance = _CiscoCasaFaMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 3)
)
_CiscoCasaFaMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoCasaFaMIBCompliances = _CiscoCasaFaMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 3, 1)
)
_CiscoCasaFaMIBGroups_ObjectIdentity = ObjectIdentity
ciscoCasaFaMIBGroups = _CiscoCasaFaMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 3, 2)
)

# Managed Objects groups

ciscoCasaFaWildcardAffGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 3, 2, 3)
)
ciscoCasaFaWildcardAffGroup.setObjects(
      *(("CISCO-CASA-FA-MIB", "ccfaWildcardAffTotalBytes"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffHCTotalBytes"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffTotalPackets"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffNumOf"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffNotifEnabled"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffHiWtrMark"),
        ("CISCO-CASA-FA-MIB", "ccfaWildAffCacheHiWtrMarkReset"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffDenies"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffDrops"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffSourceAddr"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffDestinationAddr"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffSourcePort"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffDestinationPort"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffProtocol"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffFragment"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffSourceMask"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffDestinationMask"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffSvcManagerAddr"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffSvcManagerPort"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffBytes"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffHCBytes"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffPackets"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffHCPackets"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffFlows"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffInsertTime"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffInterestTimeouts"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffAdvertiseDestAddr"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffInterestAddr"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffInterestPort"),
        ("CISCO-CASA-FA-MIB", "ccfaWildAffInterestPacketSpec"),
        ("CISCO-CASA-FA-MIB", "ccfaWildAffInterestTickelSpec"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffDispatch"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffDispatchAddr"))
)
if mibBuilder.loadTexts:
    ciscoCasaFaWildcardAffGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCasaFaWildcardAffGroup.setDescription("CASA Wildcard Affinity objects.")

ciscoCasaFaDispatchGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 3, 2, 5)
)
ciscoCasaFaDispatchGroup.setObjects(
      *(("CISCO-CASA-FA-MIB", "ccfaDispatchBytesIn"),
        ("CISCO-CASA-FA-MIB", "ccfaDispatchHCBytesIn"),
        ("CISCO-CASA-FA-MIB", "ccfaDispatchBytesOut"),
        ("CISCO-CASA-FA-MIB", "ccfaDispatchHCBytesOut"),
        ("CISCO-CASA-FA-MIB", "ccfaDispatchPacketsIn"),
        ("CISCO-CASA-FA-MIB", "ccfaDispatchHCPacketsIn"),
        ("CISCO-CASA-FA-MIB", "ccfaDispatchPacketsOut"),
        ("CISCO-CASA-FA-MIB", "ccfaDispatchHCPacketsOut"),
        ("CISCO-CASA-FA-MIB", "ccfaDispatchFlows"))
)
if mibBuilder.loadTexts:
    ciscoCasaFaDispatchGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCasaFaDispatchGroup.setDescription("CASA affinity dispatch statistics.")

ciscoCasaFaADGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 3, 2, 6)
)
ciscoCasaFaADGroup.setObjects(
    ("CISCO-CASA-FA-MIB", "ccfaAdvertisedDispatchAddress")
)
if mibBuilder.loadTexts:
    ciscoCasaFaADGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCasaFaADGroup.setDescription("CASA advertised address, dispatch address correlation group.")


# Notification objects

ciscoCasaFaWildcardAffCreated = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 2, 1)
)
ciscoCasaFaWildcardAffCreated.setObjects(
      *(("CISCO-CASA-FA-MIB", "ccfaWildcardAffSourceAddr"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffDestinationAddr"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffSourcePort"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffDestinationPort"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffProtocol"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffFragment"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffSourceMask"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffDestinationMask"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffSvcManagerAddr"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffSvcManagerPort"))
)
if mibBuilder.loadTexts:
    ciscoCasaFaWildcardAffCreated.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCasaFaWildcardAffCreated.setDescription("This notification indicates that this CASA Forwarding Agent has created a Wildcard Affinity entry. This is gated on ccfaWildcardAffNotifEnabled.")

ciscoCasaFaWildcardAffDeleted = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 2, 2)
)
ciscoCasaFaWildcardAffDeleted.setObjects(
      *(("CISCO-CASA-FA-MIB", "ccfaWildcardAffSourceAddr"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffDestinationAddr"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffSourcePort"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffDestinationPort"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffProtocol"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffFragment"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffSourceMask"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffDestinationMask"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffSvcManagerAddr"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffSvcManagerPort"),
        ("CISCO-CASA-FA-MIB", "ccfaWildcardAffFlows"))
)
if mibBuilder.loadTexts:
    ciscoCasaFaWildcardAffDeleted.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCasaFaWildcardAffDeleted.setDescription("This notification indicates that this CASA Forwarding Agent has deleted this Wildcard Affinity entry. This is gated on ccfaWildcardAffNotifEnabled.")


# Notifications groups

ciscoCasaFaNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 3, 2, 7)
)
ciscoCasaFaNotifGroup.setObjects(
      *(("CISCO-CASA-FA-MIB", "ciscoCasaFaWildcardAffCreated"),
        ("CISCO-CASA-FA-MIB", "ciscoCasaFaWildcardAffDeleted"))
)
if mibBuilder.loadTexts:
    ciscoCasaFaNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCasaFaNotifGroup.setDescription("A collection of objects providing CASA notifications.")


# Agent capabilities


# Module compliance

ciscoCasaFaMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 115, 3, 1, 1)
)
ciscoCasaFaMIBCompliance.setObjects(
      *(("CISCO-CASA-FA-MIB", "ciscoCasaFaWildcardAffGroup"),
        ("CISCO-CASA-FA-MIB", "ciscoCasaFaDispatchGroup"),
        ("CISCO-CASA-FA-MIB", "ciscoCasaFaADGroup"),
        ("CISCO-CASA-FA-MIB", "ciscoCasaFaNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoCasaFaMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCasaFaMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco CASA FA MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CASA-FA-MIB",
    **{"CasaWildcardAffIndex": CasaWildcardAffIndex,
       "CasaInterestPacketSpecification": CasaInterestPacketSpecification,
       "ciscoCasaFaMIB": ciscoCasaFaMIB,
       "ciscoCasaFaMIBObjects": ciscoCasaFaMIBObjects,
       "ccfaGlobal": ccfaGlobal,
       "ccfaStats": ccfaStats,
       "ccfaWildcardAff": ccfaWildcardAff,
       "ccfaWildcardAffTotalBytes": ccfaWildcardAffTotalBytes,
       "ccfaWildcardAffHCTotalBytes": ccfaWildcardAffHCTotalBytes,
       "ccfaWildcardAffTotalPackets": ccfaWildcardAffTotalPackets,
       "ccfaWildcardAffNumOf": ccfaWildcardAffNumOf,
       "ccfaWildcardAffNotifEnabled": ccfaWildcardAffNotifEnabled,
       "ccfaWildcardAffTable": ccfaWildcardAffTable,
       "ccfaWildcardAffEntry": ccfaWildcardAffEntry,
       "ccfaWildcardAffIndex": ccfaWildcardAffIndex,
       "ccfaWildcardAffSourceAddr": ccfaWildcardAffSourceAddr,
       "ccfaWildcardAffDestinationAddr": ccfaWildcardAffDestinationAddr,
       "ccfaWildcardAffSourcePort": ccfaWildcardAffSourcePort,
       "ccfaWildcardAffDestinationPort": ccfaWildcardAffDestinationPort,
       "ccfaWildcardAffProtocol": ccfaWildcardAffProtocol,
       "ccfaWildcardAffFragment": ccfaWildcardAffFragment,
       "ccfaWildcardAffSourceMask": ccfaWildcardAffSourceMask,
       "ccfaWildcardAffDestinationMask": ccfaWildcardAffDestinationMask,
       "ccfaWildcardAffSvcManagerAddr": ccfaWildcardAffSvcManagerAddr,
       "ccfaWildcardAffSvcManagerPort": ccfaWildcardAffSvcManagerPort,
       "ccfaWildcardAffBytes": ccfaWildcardAffBytes,
       "ccfaWildcardAffHCBytes": ccfaWildcardAffHCBytes,
       "ccfaWildcardAffPackets": ccfaWildcardAffPackets,
       "ccfaWildcardAffHCPackets": ccfaWildcardAffHCPackets,
       "ccfaWildcardAffFlows": ccfaWildcardAffFlows,
       "ccfaWildcardAffInsertTime": ccfaWildcardAffInsertTime,
       "ccfaWildcardAffInterestTimeouts": ccfaWildcardAffInterestTimeouts,
       "ccfaWildcardAffAdvertiseDestAddr": ccfaWildcardAffAdvertiseDestAddr,
       "ccfaWildcardAffInterestAddr": ccfaWildcardAffInterestAddr,
       "ccfaWildcardAffInterestPort": ccfaWildcardAffInterestPort,
       "ccfaWildAffInterestPacketSpec": ccfaWildAffInterestPacketSpec,
       "ccfaWildAffInterestTickelSpec": ccfaWildAffInterestTickelSpec,
       "ccfaWildcardAffDispatch": ccfaWildcardAffDispatch,
       "ccfaWildcardAffDispatchAddr": ccfaWildcardAffDispatchAddr,
       "ccfaWildcardAffHiWtrMark": ccfaWildcardAffHiWtrMark,
       "ccfaWildAffCacheHiWtrMarkReset": ccfaWildAffCacheHiWtrMarkReset,
       "ccfaWildcardAffDenies": ccfaWildcardAffDenies,
       "ccfaWildcardAffDrops": ccfaWildcardAffDrops,
       "ccfaDispatchStats": ccfaDispatchStats,
       "ccfaDispatchStatsTable": ccfaDispatchStatsTable,
       "ccfaDispatchStatsEntry": ccfaDispatchStatsEntry,
       "ccfaDispatchAddress": ccfaDispatchAddress,
       "ccfaDispatchBytesIn": ccfaDispatchBytesIn,
       "ccfaDispatchHCBytesIn": ccfaDispatchHCBytesIn,
       "ccfaDispatchBytesOut": ccfaDispatchBytesOut,
       "ccfaDispatchHCBytesOut": ccfaDispatchHCBytesOut,
       "ccfaDispatchPacketsIn": ccfaDispatchPacketsIn,
       "ccfaDispatchHCPacketsIn": ccfaDispatchHCPacketsIn,
       "ccfaDispatchPacketsOut": ccfaDispatchPacketsOut,
       "ccfaDispatchHCPacketsOut": ccfaDispatchHCPacketsOut,
       "ccfaDispatchFlows": ccfaDispatchFlows,
       "ccfaAdvertisedDispatchTable": ccfaAdvertisedDispatchTable,
       "ccfaAdvertisedDispatchEntry": ccfaAdvertisedDispatchEntry,
       "ccfaAdvertisedAddress": ccfaAdvertisedAddress,
       "ccfaAdvertisedDispatchAddress": ccfaAdvertisedDispatchAddress,
       "ciscoCasaFaMIBNotificationPrefix": ciscoCasaFaMIBNotificationPrefix,
       "ciscoCasaFaMIBNotifications": ciscoCasaFaMIBNotifications,
       "ciscoCasaFaWildcardAffCreated": ciscoCasaFaWildcardAffCreated,
       "ciscoCasaFaWildcardAffDeleted": ciscoCasaFaWildcardAffDeleted,
       "ciscoCasaFaMIBConformance": ciscoCasaFaMIBConformance,
       "ciscoCasaFaMIBCompliances": ciscoCasaFaMIBCompliances,
       "ciscoCasaFaMIBCompliance": ciscoCasaFaMIBCompliance,
       "ciscoCasaFaMIBGroups": ciscoCasaFaMIBGroups,
       "ciscoCasaFaWildcardAffGroup": ciscoCasaFaWildcardAffGroup,
       "ciscoCasaFaDispatchGroup": ciscoCasaFaDispatchGroup,
       "ciscoCasaFaADGroup": ciscoCasaFaADGroup,
       "ciscoCasaFaNotifGroup": ciscoCasaFaNotifGroup}
)
