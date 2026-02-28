# SNMP MIB module (CISCO-IETF-DHCP-SERVER-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IETF-DHCP-SERVER-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:32:06 2026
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

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(InetAddressIPv4,
 InetAddressPrefixLength) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddressIPv4",
    "InetAddressPrefixLength")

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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoIetfDhcpSrvMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 102)
)
if mibBuilder.loadTexts:
    ciscoIetfDhcpSrvMIB.setRevisions(
        ("2007-03-27 00:00",
         "2007-02-14 12:00",
         "2004-03-01 12:00")
    )
if mibBuilder.loadTexts:
    ciscoIetfDhcpSrvMIB.setLastUpdated("200703270000Z")
if mibBuilder.loadTexts:
    ciscoIetfDhcpSrvMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoIetfDhcpSrvMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-dhcp-mib@cisco.com")
if mibBuilder.loadTexts:
    ciscoIetfDhcpSrvMIB.setDescription("The MIB module for entities implementing the server side of the Bootstrap Protocol (BOOTP) and the Dynamic Host Configuration protocol (DHCP) for Internet Protocol version 4(IPv4). This MIB does not include support for Dynamic DNS (DDNS) updating nor for the DHCP Failover Protocol.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CDhcpv4PhysicalAddress(TextualConvention, OctetString):
    status = "current"
    displayHint = "1d,1d,1x:1x:1x:1x:1x:1x"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(18, 18),
    )
    fixed_length = 18

    if mibBuilder.loadTexts:
        description = "A DHCP-specific encoding of the physical address type and physical address, intended to mirror the representation of physical addresses in DHCP messages. The first octet of this object contains the hardware type from the 'htype' field of the DHCP message, the second octet of this object contains the hardware length from the 'hlen' field, and the remaining octets contain the hardware address from the 'chaddr' field."
    if mibBuilder.loadTexts:
        reference = "RFC 2131"


# MIB Managed Objects in the order of their OIDs

_CiscoIetfDhcpv4SrvMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoIetfDhcpv4SrvMIBNotifs = _CiscoIetfDhcpv4SrvMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 0)
)
_CDhcpv4ServerNotificationPrefix_ObjectIdentity = ObjectIdentity
cDhcpv4ServerNotificationPrefix = _CDhcpv4ServerNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 0, 2)
)
_CDhcpv4ServerNotifications_ObjectIdentity = ObjectIdentity
cDhcpv4ServerNotifications = _CDhcpv4ServerNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 0, 2, 0)
)
_CiscoIetfDhcpv4SrvMIBObjects_ObjectIdentity = ObjectIdentity
ciscoIetfDhcpv4SrvMIBObjects = _CiscoIetfDhcpv4SrvMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1)
)
_CDhcpv4SrvSystem_ObjectIdentity = ObjectIdentity
cDhcpv4SrvSystem = _CDhcpv4SrvSystem_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 1)
)
if mibBuilder.loadTexts:
    cDhcpv4SrvSystem.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4SrvSystem.setDescription("Group of objects that are related to the overall system.")


class _CDhcpv4SrvSystemDescr_Type(SnmpAdminString):
    """Custom type cDhcpv4SrvSystemDescr based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CDhcpv4SrvSystemDescr_Type.__name__ = "SnmpAdminString"
_CDhcpv4SrvSystemDescr_Object = MibScalar
cDhcpv4SrvSystemDescr = _CDhcpv4SrvSystemDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 1, 1),
    _CDhcpv4SrvSystemDescr_Type()
)
cDhcpv4SrvSystemDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4SrvSystemDescr.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4SrvSystemDescr.setDescription("A textual description of the server. This value should include the full name and version identification of the server.")
_CDhcpv4SrvSystemObjectID_Type = ObjectIdentifier
_CDhcpv4SrvSystemObjectID_Object = MibScalar
cDhcpv4SrvSystemObjectID = _CDhcpv4SrvSystemObjectID_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 1, 2),
    _CDhcpv4SrvSystemObjectID_Type()
)
cDhcpv4SrvSystemObjectID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4SrvSystemObjectID.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4SrvSystemObjectID.setDescription("The vendor's authoritative identification of the network management subsystem contained in this entity. This value is allocated within the SMI enterprise subtree (1.3.6.1.4.1) and provides an easy and unambiguous means for determining what kind of server is being managed. For example, if vendor Ohso Soft, Inc. is assigned the subtree 1.3.6.1.4.1.4242, it may assign the identifier 1.3.6.1.4.1.4242.1.1 to its Ursa DHCP Server.")
_CBootpCounters_ObjectIdentity = ObjectIdentity
cBootpCounters = _CBootpCounters_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 2)
)
if mibBuilder.loadTexts:
    cBootpCounters.setStatus("current")
if mibBuilder.loadTexts:
    cBootpCounters.setDescription("Group of objects that count various BOOTP events.")
_CBootpCountRequests_Type = Counter32
_CBootpCountRequests_Object = MibScalar
cBootpCountRequests = _CBootpCountRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 2, 1),
    _CBootpCountRequests_Type()
)
cBootpCountRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cBootpCountRequests.setStatus("current")
if mibBuilder.loadTexts:
    cBootpCountRequests.setReference("RFC-2131.")
if mibBuilder.loadTexts:
    cBootpCountRequests.setDescription("The number of packets received that contain a Message Type of 1 (BOOTREQUEST) in the first octet and do not contain option number 53 (DHCP Message Type) in the options.")
_CBootpCountInvalids_Type = Counter32
_CBootpCountInvalids_Object = MibScalar
cBootpCountInvalids = _CBootpCountInvalids_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 2, 2),
    _CBootpCountInvalids_Type()
)
cBootpCountInvalids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cBootpCountInvalids.setStatus("current")
if mibBuilder.loadTexts:
    cBootpCountInvalids.setDescription("The number of packets received that do not contain a Message Type of 1 (BOOTREQUEST) in the first octet or are not valid BOOTP packets (e.g., too short, invalid field in packet header).")
_CBootpCountReplies_Type = Counter32
_CBootpCountReplies_Object = MibScalar
cBootpCountReplies = _CBootpCountReplies_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 2, 3),
    _CBootpCountReplies_Type()
)
cBootpCountReplies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cBootpCountReplies.setStatus("current")
if mibBuilder.loadTexts:
    cBootpCountReplies.setReference("RFC-2131.")
if mibBuilder.loadTexts:
    cBootpCountReplies.setDescription("The number of packets sent that contain a Message Type of 2 (BOOTREPLY) in the first octet and do not contain option number 53 (DHCP Message Type) in the options.")
_CBootpCountDropUnknownClients_Type = Counter32
_CBootpCountDropUnknownClients_Object = MibScalar
cBootpCountDropUnknownClients = _CBootpCountDropUnknownClients_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 2, 4),
    _CBootpCountDropUnknownClients_Type()
)
cBootpCountDropUnknownClients.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cBootpCountDropUnknownClients.setStatus("current")
if mibBuilder.loadTexts:
    cBootpCountDropUnknownClients.setDescription("The number of BOOTP packets dropped due to the server not recognizing or not providing service to the hardware address received in the incoming packet.")
_CBootpCountDropNotServingSubnet_Type = Counter32
_CBootpCountDropNotServingSubnet_Object = MibScalar
cBootpCountDropNotServingSubnet = _CBootpCountDropNotServingSubnet_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 2, 5),
    _CBootpCountDropNotServingSubnet_Type()
)
cBootpCountDropNotServingSubnet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cBootpCountDropNotServingSubnet.setStatus("current")
if mibBuilder.loadTexts:
    cBootpCountDropNotServingSubnet.setDescription("The number of BOOTP packets dropped due to the server not being configured or not otherwise able to serve addresses on the subnet from which this message was received.")
_CDhcpv4Counters_ObjectIdentity = ObjectIdentity
cDhcpv4Counters = _CDhcpv4Counters_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 3)
)
if mibBuilder.loadTexts:
    cDhcpv4Counters.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4Counters.setDescription("Group of objects that count various DHCPv4 events.")
_CDhcpv4CountDiscovers_Type = Counter32
_CDhcpv4CountDiscovers_Object = MibScalar
cDhcpv4CountDiscovers = _CDhcpv4CountDiscovers_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 3, 1),
    _CDhcpv4CountDiscovers_Type()
)
cDhcpv4CountDiscovers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4CountDiscovers.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4CountDiscovers.setReference("RFC2131; RFC2132, section 9.6.")
if mibBuilder.loadTexts:
    cDhcpv4CountDiscovers.setDescription("The number of DHCPDISCOVER (option 53 with value 1) packets received.")
_CDhcpv4CountOffers_Type = Counter32
_CDhcpv4CountOffers_Object = MibScalar
cDhcpv4CountOffers = _CDhcpv4CountOffers_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 3, 2),
    _CDhcpv4CountOffers_Type()
)
cDhcpv4CountOffers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4CountOffers.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4CountOffers.setReference("RFC2131; RFC2132, section 9.6.")
if mibBuilder.loadTexts:
    cDhcpv4CountOffers.setDescription("The number of DHCPOFFER (option 53 with value 2) packets sent.")
_CDhcpv4CountRequests_Type = Counter32
_CDhcpv4CountRequests_Object = MibScalar
cDhcpv4CountRequests = _CDhcpv4CountRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 3, 3),
    _CDhcpv4CountRequests_Type()
)
cDhcpv4CountRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4CountRequests.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4CountRequests.setReference("RFC2131; RFC2132, section 9.6.")
if mibBuilder.loadTexts:
    cDhcpv4CountRequests.setDescription("The number of DHCPREQUEST (option 53 with value 3) packets received.")
_CDhcpv4CountDeclines_Type = Counter32
_CDhcpv4CountDeclines_Object = MibScalar
cDhcpv4CountDeclines = _CDhcpv4CountDeclines_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 3, 4),
    _CDhcpv4CountDeclines_Type()
)
cDhcpv4CountDeclines.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4CountDeclines.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4CountDeclines.setReference("RFC2131; RFC2132, section 9.6.")
if mibBuilder.loadTexts:
    cDhcpv4CountDeclines.setDescription("The number of DHCPDECLINE (option 53 with value 4) packets received.")
_CDhcpv4CountAcks_Type = Counter32
_CDhcpv4CountAcks_Object = MibScalar
cDhcpv4CountAcks = _CDhcpv4CountAcks_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 3, 5),
    _CDhcpv4CountAcks_Type()
)
cDhcpv4CountAcks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4CountAcks.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4CountAcks.setReference("RFC2131; RFC2132, section 9.6.")
if mibBuilder.loadTexts:
    cDhcpv4CountAcks.setDescription("The number of DHCPACK (option 53 with value 5) packets sent.")
_CDhcpv4CountNaks_Type = Counter32
_CDhcpv4CountNaks_Object = MibScalar
cDhcpv4CountNaks = _CDhcpv4CountNaks_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 3, 6),
    _CDhcpv4CountNaks_Type()
)
cDhcpv4CountNaks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4CountNaks.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4CountNaks.setReference("RFC2131; RFC2132, section 9.6.")
if mibBuilder.loadTexts:
    cDhcpv4CountNaks.setDescription("The number of DHCPNACK (option 53 with value 6) packets sent.")
_CDhcpv4CountReleases_Type = Counter32
_CDhcpv4CountReleases_Object = MibScalar
cDhcpv4CountReleases = _CDhcpv4CountReleases_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 3, 7),
    _CDhcpv4CountReleases_Type()
)
cDhcpv4CountReleases.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4CountReleases.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4CountReleases.setReference("RFC2131; RFC2132, section 9.6.")
if mibBuilder.loadTexts:
    cDhcpv4CountReleases.setDescription("The number of DHCPRELEASE (option 53 with value 7) packets received.")
_CDhcpv4CountInforms_Type = Counter32
_CDhcpv4CountInforms_Object = MibScalar
cDhcpv4CountInforms = _CDhcpv4CountInforms_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 3, 8),
    _CDhcpv4CountInforms_Type()
)
cDhcpv4CountInforms.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4CountInforms.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4CountInforms.setReference("RFC2131; RFC2132, section 9.6.")
if mibBuilder.loadTexts:
    cDhcpv4CountInforms.setDescription("The number of DHCPINFORM (option 53 with value 8) packets received.")
_CDhcpv4CountInvalids_Type = Counter32
_CDhcpv4CountInvalids_Object = MibScalar
cDhcpv4CountInvalids = _CDhcpv4CountInvalids_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 3, 10),
    _CDhcpv4CountInvalids_Type()
)
cDhcpv4CountInvalids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4CountInvalids.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4CountInvalids.setDescription("The number of DHCP packets received whose DHCP message type (i.e., option number 53) is not understood or handled by the server.")
_CDhcpv4CountDropUnknownClient_Type = Counter32
_CDhcpv4CountDropUnknownClient_Object = MibScalar
cDhcpv4CountDropUnknownClient = _CDhcpv4CountDropUnknownClient_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 3, 11),
    _CDhcpv4CountDropUnknownClient_Type()
)
cDhcpv4CountDropUnknownClient.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4CountDropUnknownClient.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4CountDropUnknownClient.setDescription("The number of DHCP packets dropped due to the server not recognizing or not providing service to the client-id and/or hardware address received in the incoming packet.")
_CDhcpv4CountDropNotServingSubnet_Type = Counter32
_CDhcpv4CountDropNotServingSubnet_Object = MibScalar
cDhcpv4CountDropNotServingSubnet = _CDhcpv4CountDropNotServingSubnet_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 3, 12),
    _CDhcpv4CountDropNotServingSubnet_Type()
)
cDhcpv4CountDropNotServingSubnet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4CountDropNotServingSubnet.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4CountDropNotServingSubnet.setDescription("The number of DHCP packets dropped due to the server not being configured or not otherwise able to serve addresses on the subnet from which this message was received.")
_CDhcpv4SrvConfiguration_ObjectIdentity = ObjectIdentity
cDhcpv4SrvConfiguration = _CDhcpv4SrvConfiguration_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4)
)
if mibBuilder.loadTexts:
    cDhcpv4SrvConfiguration.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4SrvConfiguration.setDescription("Objects that contain pre-configured and dynamic configuration information.")
_CDhcpv4ServerSharedNetTable_Object = MibTable
cDhcpv4ServerSharedNetTable = _CDhcpv4ServerSharedNetTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cDhcpv4ServerSharedNetTable.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerSharedNetTable.setDescription("A list of shared networks that are configured in the server. A shared network is the logical aggregation of one or more subnets that share a common network segment (e.g., multi- tapped coaxial cable, wiring hub, or switch). This table is present ONLY for those servers that organize the ranges of addresses available for assignment where a higher-level grouping (i.e., the 'shared' network) exists above ranges and subnets.")
_CDhcpv4ServerSharedNetEntry_Object = MibTableRow
cDhcpv4ServerSharedNetEntry = _CDhcpv4ServerSharedNetEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 1, 1)
)
cDhcpv4ServerSharedNetEntry.setIndexNames(
    (0, "CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerSharedNetName"),
)
if mibBuilder.loadTexts:
    cDhcpv4ServerSharedNetEntry.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerSharedNetEntry.setDescription("A logical row in the cDhcpv4ServerSharedNetTable.")


class _CDhcpv4ServerSharedNetName_Type(SnmpAdminString):
    """Custom type cDhcpv4ServerSharedNetName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 100),
    )


_CDhcpv4ServerSharedNetName_Type.__name__ = "SnmpAdminString"
_CDhcpv4ServerSharedNetName_Object = MibTableColumn
cDhcpv4ServerSharedNetName = _CDhcpv4ServerSharedNetName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 1, 1, 1),
    _CDhcpv4ServerSharedNetName_Type()
)
cDhcpv4ServerSharedNetName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cDhcpv4ServerSharedNetName.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerSharedNetName.setDescription("The name of the shared network, which uniquely identifies an entry in the cDhcpv4ServerSharedNetTable.")
_CDhcpv4ServerSharedNetFreeAddrLowThreshold_Type = Unsigned32
_CDhcpv4ServerSharedNetFreeAddrLowThreshold_Object = MibTableColumn
cDhcpv4ServerSharedNetFreeAddrLowThreshold = _CDhcpv4ServerSharedNetFreeAddrLowThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 1, 1, 2),
    _CDhcpv4ServerSharedNetFreeAddrLowThreshold_Type()
)
cDhcpv4ServerSharedNetFreeAddrLowThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cDhcpv4ServerSharedNetFreeAddrLowThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerSharedNetFreeAddrLowThreshold.setDescription("The low threshold for available free addresses in this shared network. If the value for available free addresses in this shared network becomes equal to or less than this value, a cDhcpv4ServerFreeAddressLow event is generated for this shared network. No more cDhcpv4ServerFreeAddressLow events will be generated for this subnet during this execution of the DHCP server until the value for available free addresses has exceeded the value of cDhcpv4ServerSharedNetFreeAddrHighThreshold.")
_CDhcpv4ServerSharedNetFreeAddrHighThreshold_Type = Unsigned32
_CDhcpv4ServerSharedNetFreeAddrHighThreshold_Object = MibTableColumn
cDhcpv4ServerSharedNetFreeAddrHighThreshold = _CDhcpv4ServerSharedNetFreeAddrHighThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 1, 1, 3),
    _CDhcpv4ServerSharedNetFreeAddrHighThreshold_Type()
)
cDhcpv4ServerSharedNetFreeAddrHighThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cDhcpv4ServerSharedNetFreeAddrHighThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerSharedNetFreeAddrHighThreshold.setDescription("The high threshold for available free addresses in this shared network. If a cDhcpv4ServerFreeAddressLow event was generated for this subnet, and the value for available free addresses has exceeded the value of cDhcpv4ServerSubnetFreeAddrHighThreshold, then a cDhcpv4ServerFreeAddressHigh event will be generated. No more cDhcpv4ServerFreeAddressHigh events will be generated for this subnet during this execution of the DHCP server until the value for available free addresses becomes equal to or less than the value of cDhcpv4ServerSubnetFreeAddrLowThreshold.")
_CDhcpv4ServerSharedNetFreeAddresses_Type = Unsigned32
_CDhcpv4ServerSharedNetFreeAddresses_Object = MibTableColumn
cDhcpv4ServerSharedNetFreeAddresses = _CDhcpv4ServerSharedNetFreeAddresses_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 1, 1, 4),
    _CDhcpv4ServerSharedNetFreeAddresses_Type()
)
cDhcpv4ServerSharedNetFreeAddresses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4ServerSharedNetFreeAddresses.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerSharedNetFreeAddresses.setDescription("The number of IPv4 addresses which are available within this shared network. If the server does not count free addresses by shared network segment, this value will be zero.")
_CDhcpv4ServerSharedNetReservedAddresses_Type = Unsigned32
_CDhcpv4ServerSharedNetReservedAddresses_Object = MibTableColumn
cDhcpv4ServerSharedNetReservedAddresses = _CDhcpv4ServerSharedNetReservedAddresses_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 1, 1, 5),
    _CDhcpv4ServerSharedNetReservedAddresses_Type()
)
cDhcpv4ServerSharedNetReservedAddresses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4ServerSharedNetReservedAddresses.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerSharedNetReservedAddresses.setDescription("The number of IPv4 addresses which are reserved (not available for assignment) within this shared network. If the server does not count reserved addresses by shared network segment, this value will be zero.")
_CDhcpv4ServerSharedNetTotalAddresses_Type = Unsigned32
_CDhcpv4ServerSharedNetTotalAddresses_Object = MibTableColumn
cDhcpv4ServerSharedNetTotalAddresses = _CDhcpv4ServerSharedNetTotalAddresses_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 1, 1, 6),
    _CDhcpv4ServerSharedNetTotalAddresses_Type()
)
cDhcpv4ServerSharedNetTotalAddresses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4ServerSharedNetTotalAddresses.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerSharedNetTotalAddresses.setDescription("The number of IPv4 addresses which are available within this shared network. If the server does not count total addresses by shared network segment, this value will be zero.")
_CDhcpv4ServerSubnetTable_Object = MibTable
cDhcpv4ServerSubnetTable = _CDhcpv4ServerSubnetTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 2)
)
if mibBuilder.loadTexts:
    cDhcpv4ServerSubnetTable.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerSubnetTable.setDescription("A list of subnets that are configured in this server.")
_CDhcpv4ServerSubnetEntry_Object = MibTableRow
cDhcpv4ServerSubnetEntry = _CDhcpv4ServerSubnetEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 2, 1)
)
cDhcpv4ServerSubnetEntry.setIndexNames(
    (0, "CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerSubnetAddress"),
)
if mibBuilder.loadTexts:
    cDhcpv4ServerSubnetEntry.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerSubnetEntry.setDescription("A logical row in the cDhcpv4ServerSubnetTable.")
_CDhcpv4ServerSubnetAddress_Type = InetAddressIPv4
_CDhcpv4ServerSubnetAddress_Object = MibTableColumn
cDhcpv4ServerSubnetAddress = _CDhcpv4ServerSubnetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 2, 1, 1),
    _CDhcpv4ServerSubnetAddress_Type()
)
cDhcpv4ServerSubnetAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cDhcpv4ServerSubnetAddress.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerSubnetAddress.setDescription("The IPv4 address of the subnet entry in the cDhcpv4ServerSubnetTable.")
_CDhcpv4ServerSubnetMask_Type = InetAddressPrefixLength
_CDhcpv4ServerSubnetMask_Object = MibTableColumn
cDhcpv4ServerSubnetMask = _CDhcpv4ServerSubnetMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 2, 1, 2),
    _CDhcpv4ServerSubnetMask_Type()
)
cDhcpv4ServerSubnetMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4ServerSubnetMask.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerSubnetMask.setDescription("The subnet mask of the subnet. This MUST be the same as the value of DHCP option 1 offered to clients on this subnet.")


class _CDhcpv4ServerSubnetSharedNetworkName_Type(SnmpAdminString):
    """Custom type cDhcpv4ServerSubnetSharedNetworkName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 100),
    )


_CDhcpv4ServerSubnetSharedNetworkName_Type.__name__ = "SnmpAdminString"
_CDhcpv4ServerSubnetSharedNetworkName_Object = MibTableColumn
cDhcpv4ServerSubnetSharedNetworkName = _CDhcpv4ServerSubnetSharedNetworkName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 2, 1, 3),
    _CDhcpv4ServerSubnetSharedNetworkName_Type()
)
cDhcpv4ServerSubnetSharedNetworkName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4ServerSubnetSharedNetworkName.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerSubnetSharedNetworkName.setDescription("The shared subnet name (used as an index into the server shared subnet table) to which this subnet belongs. This value will be null for servers that do not organize or describe networks in this manner.")
_CDhcpv4ServerSubnetFreeAddrLowThreshold_Type = Unsigned32
_CDhcpv4ServerSubnetFreeAddrLowThreshold_Object = MibTableColumn
cDhcpv4ServerSubnetFreeAddrLowThreshold = _CDhcpv4ServerSubnetFreeAddrLowThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 2, 1, 4),
    _CDhcpv4ServerSubnetFreeAddrLowThreshold_Type()
)
cDhcpv4ServerSubnetFreeAddrLowThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cDhcpv4ServerSubnetFreeAddrLowThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerSubnetFreeAddrLowThreshold.setDescription("The low threshold for available free addresses in this subnet. If the value for available free addresses in this subnet becomes equal to or less than this value, a cDhcpv4ServerSubnetFreeAddrLowThreshold event will be generated for this shared network. No more cDhcpv4ServerSubnetFreeAddrLowThreshold events will be generated for this subnet during this execution of the DHCP server until the value for available free addresses has exceeded the value of cDhcpv4ServerSubnetFreeAddrHighThreshold.")
_CDhcpv4ServerSubnetFreeAddrHighThreshold_Type = Unsigned32
_CDhcpv4ServerSubnetFreeAddrHighThreshold_Object = MibTableColumn
cDhcpv4ServerSubnetFreeAddrHighThreshold = _CDhcpv4ServerSubnetFreeAddrHighThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 2, 1, 5),
    _CDhcpv4ServerSubnetFreeAddrHighThreshold_Type()
)
cDhcpv4ServerSubnetFreeAddrHighThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cDhcpv4ServerSubnetFreeAddrHighThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerSubnetFreeAddrHighThreshold.setDescription("The high threshold for available free addresses in this subnet. If a cDhcpv4ServerSubnetFreeAddrLowThreshold event has been generated for this subnet, and the value for available free addresses has exceeded the value of cDhcpv4ServerSubnetFreeAddrHighThreshold, then a cDhcpv4ServerFreeAddressHigh event will be generated. No more cDhcpv4ServerFreeAddressHigh events will be generated for this subnet during this execution of the DHCP server until the value for available free addresses becomes equal to or less than the value of cDhcpv4ServerSubnetFreeAddrLowThreshold.")
_CDhcpv4ServerSubnetFreeAddresses_Type = Unsigned32
_CDhcpv4ServerSubnetFreeAddresses_Object = MibTableColumn
cDhcpv4ServerSubnetFreeAddresses = _CDhcpv4ServerSubnetFreeAddresses_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 2, 1, 6),
    _CDhcpv4ServerSubnetFreeAddresses_Type()
)
cDhcpv4ServerSubnetFreeAddresses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4ServerSubnetFreeAddresses.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerSubnetFreeAddresses.setDescription("The number of free IPv4 addresses which are available in this subnet.")
_CDhcpv4ServerRangeTable_Object = MibTable
cDhcpv4ServerRangeTable = _CDhcpv4ServerRangeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 3)
)
if mibBuilder.loadTexts:
    cDhcpv4ServerRangeTable.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerRangeTable.setDescription("A list of ranges that are configured on this server.")
_CDhcpv4ServerRangeEntry_Object = MibTableRow
cDhcpv4ServerRangeEntry = _CDhcpv4ServerRangeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 3, 1)
)
cDhcpv4ServerRangeEntry.setIndexNames(
    (0, "CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerRangeStartAddress"),
    (0, "CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerRangeEndAddress"),
)
if mibBuilder.loadTexts:
    cDhcpv4ServerRangeEntry.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerRangeEntry.setDescription("A logical row in the cDhcpv4ServerRangeTable.")
_CDhcpv4ServerRangeStartAddress_Type = InetAddressIPv4
_CDhcpv4ServerRangeStartAddress_Object = MibTableColumn
cDhcpv4ServerRangeStartAddress = _CDhcpv4ServerRangeStartAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 3, 1, 1),
    _CDhcpv4ServerRangeStartAddress_Type()
)
cDhcpv4ServerRangeStartAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cDhcpv4ServerRangeStartAddress.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerRangeStartAddress.setDescription("The IPv4 address of the first address in the range. The value of cDhcpv4ServerRangeStartAddress MUST be less than or equal to the value of cDhcpv4ServerRangeEndAddress.")
_CDhcpv4ServerRangeEndAddress_Type = InetAddressIPv4
_CDhcpv4ServerRangeEndAddress_Object = MibTableColumn
cDhcpv4ServerRangeEndAddress = _CDhcpv4ServerRangeEndAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 3, 1, 2),
    _CDhcpv4ServerRangeEndAddress_Type()
)
cDhcpv4ServerRangeEndAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cDhcpv4ServerRangeEndAddress.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerRangeEndAddress.setDescription("The IPv4 address of the last address in the range. The value of cDhcpv4ServerRangeEndAddress MUST be greater than or equal to the value of cDhcpv4ServerRangeStartAddress.")
_CDhcpv4ServerRangeSubnetMask_Type = InetAddressPrefixLength
_CDhcpv4ServerRangeSubnetMask_Object = MibTableColumn
cDhcpv4ServerRangeSubnetMask = _CDhcpv4ServerRangeSubnetMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 3, 1, 3),
    _CDhcpv4ServerRangeSubnetMask_Type()
)
cDhcpv4ServerRangeSubnetMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4ServerRangeSubnetMask.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerRangeSubnetMask.setDescription("The subnet address mask for this range.")
_CDhcpv4ServerRangeInUse_Type = Gauge32
_CDhcpv4ServerRangeInUse_Object = MibTableColumn
cDhcpv4ServerRangeInUse = _CDhcpv4ServerRangeInUse_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 3, 1, 4),
    _CDhcpv4ServerRangeInUse_Type()
)
cDhcpv4ServerRangeInUse.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4ServerRangeInUse.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerRangeInUse.setDescription("The number of addresses in this range that are currently in use. This number includes those addresses whose lease has not expired and addresses which have been reserved (either by the server or through configuration).")
_CDhcpv4ServerRangeOutstandingOffers_Type = Gauge32
_CDhcpv4ServerRangeOutstandingOffers_Object = MibTableColumn
cDhcpv4ServerRangeOutstandingOffers = _CDhcpv4ServerRangeOutstandingOffers_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 3, 1, 5),
    _CDhcpv4ServerRangeOutstandingOffers_Type()
)
cDhcpv4ServerRangeOutstandingOffers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4ServerRangeOutstandingOffers.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerRangeOutstandingOffers.setDescription("The number of outstanding DHCPOFFER messages for this range is reported with this value. An offer is outstanding if the server has sent a DHCPOFFER message to a client, but has not yet received a DHCPREQUEST message from the client nor has the server-specific timeout (limiting the time in which a client can respond to the offer message) for the offer message expired.")
_CDhcpv4ServerClientTable_Object = MibTable
cDhcpv4ServerClientTable = _CDhcpv4ServerClientTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 4)
)
if mibBuilder.loadTexts:
    cDhcpv4ServerClientTable.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerClientTable.setDescription("An optional list of addresses that are known by this server. The list MUST contain addresses that have not expired. The list MUST NOT contain addresses that have never been assigned by the server UNLESS the lease is pre-configured in the server (e.g., a static lease for a host). Expired leases MAY appear during the time they are 'remembered' by the server for subsequent assignment to the same host.")
_CDhcpv4ServerClientEntry_Object = MibTableRow
cDhcpv4ServerClientEntry = _CDhcpv4ServerClientEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 4, 1)
)
cDhcpv4ServerClientEntry.setIndexNames(
    (0, "CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerClient"),
)
if mibBuilder.loadTexts:
    cDhcpv4ServerClientEntry.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerClientEntry.setDescription("A logical row in the cDhcpv4ServerClientTable.")
_CDhcpv4ServerClient_Type = InetAddressIPv4
_CDhcpv4ServerClient_Object = MibTableColumn
cDhcpv4ServerClient = _CDhcpv4ServerClient_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 4, 1, 1),
    _CDhcpv4ServerClient_Type()
)
cDhcpv4ServerClient.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cDhcpv4ServerClient.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerClient.setDescription("The IPv4 address of this entry in the cDhcpv4ServerClientTable.")
_CDhcpv4ServerClientSubnetMask_Type = InetAddressPrefixLength
_CDhcpv4ServerClientSubnetMask_Object = MibTableColumn
cDhcpv4ServerClientSubnetMask = _CDhcpv4ServerClientSubnetMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 4, 1, 2),
    _CDhcpv4ServerClientSubnetMask_Type()
)
cDhcpv4ServerClientSubnetMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4ServerClientSubnetMask.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerClientSubnetMask.setDescription("The subnet mask (DHCP option 1) provided to the client offered this address. The subnet, resulting from logically ANDing the subnet mask with the entry's IPv4 address, MUST be configured on this server and appear as a row in the cDhcpSubnetTable.")
_CDhcpv4ServerClientRange_Type = InetAddressIPv4
_CDhcpv4ServerClientRange_Object = MibTableColumn
cDhcpv4ServerClientRange = _CDhcpv4ServerClientRange_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 4, 1, 3),
    _CDhcpv4ServerClientRange_Type()
)
cDhcpv4ServerClientRange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4ServerClientRange.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerClientRange.setDescription("The starting IPv4 address (cDhcpv4ServerRangeStartAddress object) of the range to which this address belongs. If the address does not fall into one of the configured ranges (e.g., a statically configured address on a subnet) the range MAY be 0.0.0.0.")


class _CDhcpv4ServerClientLeaseType_Type(Integer32):
    """Custom type cDhcpv4ServerClientLeaseType based on Integer32"""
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
        *(("static", 1),
          ("dynamic", 2),
          ("expired", 3),
          ("configurationReserved", 4),
          ("serverReserved", 5))
    )


_CDhcpv4ServerClientLeaseType_Type.__name__ = "Integer32"
_CDhcpv4ServerClientLeaseType_Object = MibTableColumn
cDhcpv4ServerClientLeaseType = _CDhcpv4ServerClientLeaseType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 4, 1, 4),
    _CDhcpv4ServerClientLeaseType_Type()
)
cDhcpv4ServerClientLeaseType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4ServerClientLeaseType.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerClientLeaseType.setDescription("The type of this address. Types are: (1) Static addresses defined by the server configuration. (2) Dynamic addresses defined by the server configuration AND actually assigned by the server. (3) Expired dynamic addresses, previously assigned by the server, and 'remembered' for subsequent assignment to the same host. (4) Addresses reserved (i.e., not assignable) by the server configuration. (5) Addresses previously assigned by the server, but temporarily or permanently removed from assignable state for some reason, e.g., the server received an ICMP ECHOREPLY for the IPv4 address or a DHCPDECLINE message has been received for the IPv4 address.")
_CDhcpv4ServerClientTimeRemaining_Type = Unsigned32
_CDhcpv4ServerClientTimeRemaining_Object = MibTableColumn
cDhcpv4ServerClientTimeRemaining = _CDhcpv4ServerClientTimeRemaining_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 4, 1, 5),
    _CDhcpv4ServerClientTimeRemaining_Type()
)
cDhcpv4ServerClientTimeRemaining.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4ServerClientTimeRemaining.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerClientTimeRemaining.setDescription("The number of seconds until the lease expires. A value of 4294967295 (i.e., 0xFFFFFFFF) SHOULD be used for leases that have a lease time which is 'infinite' and for BOOTP leases.")


class _CDhcpv4ServerClientAllowedProtocol_Type(Integer32):
    """Custom type cDhcpv4ServerClientAllowedProtocol based on Integer32"""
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
          ("bootp", 2),
          ("dhcp", 3),
          ("bootpOrDhcp", 4))
    )


_CDhcpv4ServerClientAllowedProtocol_Type.__name__ = "Integer32"
_CDhcpv4ServerClientAllowedProtocol_Object = MibTableColumn
cDhcpv4ServerClientAllowedProtocol = _CDhcpv4ServerClientAllowedProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 4, 1, 6),
    _CDhcpv4ServerClientAllowedProtocol_Type()
)
cDhcpv4ServerClientAllowedProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4ServerClientAllowedProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerClientAllowedProtocol.setDescription("The type of protocol that is allowed to be used to serve this address. A type of none (1) indicates that the address is not available to be served (e.g., a reserved address). Type (2) is reserved for BOOTP only devices, while type (3) is reserved for DHCP only devices. A type of bootp-or-dhcp (4) can be offered to any type of client.")


class _CDhcpv4ServerClientServedProtocol_Type(Integer32):
    """Custom type cDhcpv4ServerClientServedProtocol based on Integer32"""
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
          ("bootp", 2),
          ("dhcp", 3))
    )


_CDhcpv4ServerClientServedProtocol_Type.__name__ = "Integer32"
_CDhcpv4ServerClientServedProtocol_Object = MibTableColumn
cDhcpv4ServerClientServedProtocol = _CDhcpv4ServerClientServedProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 4, 1, 7),
    _CDhcpv4ServerClientServedProtocol_Type()
)
cDhcpv4ServerClientServedProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4ServerClientServedProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerClientServedProtocol.setDescription("The type of protocol that was used when this address was assigned. This object will have the value of none (1) if the address has not been served.")
_CDhcpv4ServerClientPhysicalAddress_Type = CDhcpv4PhysicalAddress
_CDhcpv4ServerClientPhysicalAddress_Object = MibTableColumn
cDhcpv4ServerClientPhysicalAddress = _CDhcpv4ServerClientPhysicalAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 4, 1, 8),
    _CDhcpv4ServerClientPhysicalAddress_Type()
)
cDhcpv4ServerClientPhysicalAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4ServerClientPhysicalAddress.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerClientPhysicalAddress.setDescription("The hardware type and hardware address of the client that has been assigned this lease. The first octet of this object contains the hardware type from the 'htype' field of the BOOTP packet and the remaining octets contain the hardware address from the 'chaddr' field of the BOOTP packet. This object MAY be empty if the address has not been previously served.")


class _CDhcpv4ServerClientClientId_Type(OctetString):
    """Custom type cDhcpv4ServerClientClientId based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CDhcpv4ServerClientClientId_Type.__name__ = "OctetString"
_CDhcpv4ServerClientClientId_Object = MibTableColumn
cDhcpv4ServerClientClientId = _CDhcpv4ServerClientClientId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 4, 1, 9),
    _CDhcpv4ServerClientClientId_Type()
)
cDhcpv4ServerClientClientId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4ServerClientClientId.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerClientClientId.setDescription("The client-id of the client that has been assigned this lease. The client-id is the value specified in option 61 (client-id option) when the lease was assigned. This object MAY be empty if the lease has not been previously assigned or if the client-id option was not specified when the address was assigned.")


class _CDhcpv4ServerClientHostName_Type(SnmpAdminString):
    """Custom type cDhcpv4ServerClientHostName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CDhcpv4ServerClientHostName_Type.__name__ = "SnmpAdminString"
_CDhcpv4ServerClientHostName_Object = MibTableColumn
cDhcpv4ServerClientHostName = _CDhcpv4ServerClientHostName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 4, 1, 10),
    _CDhcpv4ServerClientHostName_Type()
)
cDhcpv4ServerClientHostName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4ServerClientHostName.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerClientHostName.setDescription("The host name (DHCP option 12) the client is configured to use, or if no host name was configured then the host name that the client supplied when requesting an address. While this object has a maximum size of 255 octets, a Fully-Qualified Domain Name (FQDN) consisting of a Host Name part and a Domain Name part is currently limited to 255 octets. Therefore, the sum of the string lengths for this object and the cDhcpv4ServerClientDomainName MUST be, in practice, less than 256 octets.")


class _CDhcpv4ServerClientDomainName_Type(SnmpAdminString):
    """Custom type cDhcpv4ServerClientDomainName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CDhcpv4ServerClientDomainName_Type.__name__ = "SnmpAdminString"
_CDhcpv4ServerClientDomainName_Object = MibTableColumn
cDhcpv4ServerClientDomainName = _CDhcpv4ServerClientDomainName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 4, 4, 1, 11),
    _CDhcpv4ServerClientDomainName_Type()
)
cDhcpv4ServerClientDomainName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4ServerClientDomainName.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerClientDomainName.setDescription("The domain name (DHCP option 15) assigned to the client. While this object has a maximum size of 255 octets, a Fully- Qualified Domain Name (FQDN) consisting of a Host Name part and a Domain Name part is currently limited to 255 octets, less the separator ('.') character. Therefore, the sum of the string lengths for this object and the cDhcpv4ServerClientHostName MUST be, in practice, less than 256 octets.")
_CDhcpv4ServerNotifyObjects_ObjectIdentity = ObjectIdentity
cDhcpv4ServerNotifyObjects = _CDhcpv4ServerNotifyObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 7)
)
if mibBuilder.loadTexts:
    cDhcpv4ServerNotifyObjects.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerNotifyObjects.setDescription("Objects that are used only in notifications.")
_CDhcpv4ServerNotifyDuplicateIpAddr_Type = InetAddressIPv4
_CDhcpv4ServerNotifyDuplicateIpAddr_Object = MibScalar
cDhcpv4ServerNotifyDuplicateIpAddr = _CDhcpv4ServerNotifyDuplicateIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 7, 1),
    _CDhcpv4ServerNotifyDuplicateIpAddr_Type()
)
cDhcpv4ServerNotifyDuplicateIpAddr.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cDhcpv4ServerNotifyDuplicateIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerNotifyDuplicateIpAddr.setDescription("The IPv4 address found to be a duplicate. Duplicates are detected by servers, which issue an ICMP ECHOREQUEST prior to offering an IPv4 address lease, or by a client issuing a gratuitous ARP message and reported through a DHCPDECLINE message.")
_CDhcpv4ServerNotifyDuplicateMac_Type = CDhcpv4PhysicalAddress
_CDhcpv4ServerNotifyDuplicateMac_Object = MibScalar
cDhcpv4ServerNotifyDuplicateMac = _CDhcpv4ServerNotifyDuplicateMac_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 7, 2),
    _CDhcpv4ServerNotifyDuplicateMac_Type()
)
cDhcpv4ServerNotifyDuplicateMac.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cDhcpv4ServerNotifyDuplicateMac.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerNotifyDuplicateMac.setDescription("The offending MAC address which caused a duplicate IPv4 address to be detected, if captured by the server, else 00-00- 00-00-00-00.")


class _CDhcpv4ServerNotifyClientOrServerDetected_Type(Integer32):
    """Custom type cDhcpv4ServerNotifyClientOrServerDetected based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("client", 1),
          ("server", 2))
    )


_CDhcpv4ServerNotifyClientOrServerDetected_Type.__name__ = "Integer32"
_CDhcpv4ServerNotifyClientOrServerDetected_Object = MibScalar
cDhcpv4ServerNotifyClientOrServerDetected = _CDhcpv4ServerNotifyClientOrServerDetected_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 7, 3),
    _CDhcpv4ServerNotifyClientOrServerDetected_Type()
)
cDhcpv4ServerNotifyClientOrServerDetected.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cDhcpv4ServerNotifyClientOrServerDetected.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerNotifyClientOrServerDetected.setDescription("Duplicate IPv4 addresses can be detected either by a server, using an ICMP ECHO message, or by a client using ARP. This object is set by the server to (1) if the client used DHCPDECLINE to mark the offered address as in-use, or to (2) if the server discovered the address in use by some client before offering it.")
_CDhcpv4ServerNotifyServerStart_Type = DateAndTime
_CDhcpv4ServerNotifyServerStart_Object = MibScalar
cDhcpv4ServerNotifyServerStart = _CDhcpv4ServerNotifyServerStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 7, 4),
    _CDhcpv4ServerNotifyServerStart_Type()
)
cDhcpv4ServerNotifyServerStart.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cDhcpv4ServerNotifyServerStart.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerNotifyServerStart.setDescription("The date and time when the server began operation.")
_CDhcpv4ServerNotifyServerStop_Type = DateAndTime
_CDhcpv4ServerNotifyServerStop_Object = MibScalar
cDhcpv4ServerNotifyServerStop = _CDhcpv4ServerNotifyServerStop_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 7, 5),
    _CDhcpv4ServerNotifyServerStop_Type()
)
cDhcpv4ServerNotifyServerStop.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cDhcpv4ServerNotifyServerStop.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerNotifyServerStop.setDescription("The date and time when the server ceased operation.")
_CBootpHCCounters_ObjectIdentity = ObjectIdentity
cBootpHCCounters = _CBootpHCCounters_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 8)
)
if mibBuilder.loadTexts:
    cBootpHCCounters.setStatus("current")
if mibBuilder.loadTexts:
    cBootpHCCounters.setDescription("Group of high capacity objects that count various BOOTP events.")
_CBootpHCCountRequests_Type = Counter64
_CBootpHCCountRequests_Object = MibScalar
cBootpHCCountRequests = _CBootpHCCountRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 8, 1),
    _CBootpHCCountRequests_Type()
)
cBootpHCCountRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cBootpHCCountRequests.setStatus("current")
if mibBuilder.loadTexts:
    cBootpHCCountRequests.setReference("RFC-2131.")
if mibBuilder.loadTexts:
    cBootpHCCountRequests.setDescription("The number of packets received that contain a Message Type of 1 (BOOTREQUEST) in the first octet and do not contain option number 53 (DHCP Message Type) in the options.")
_CBootpHCCountInvalids_Type = Counter64
_CBootpHCCountInvalids_Object = MibScalar
cBootpHCCountInvalids = _CBootpHCCountInvalids_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 8, 2),
    _CBootpHCCountInvalids_Type()
)
cBootpHCCountInvalids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cBootpHCCountInvalids.setStatus("current")
if mibBuilder.loadTexts:
    cBootpHCCountInvalids.setDescription("The number of packets received that do not contain a Message Type of 1 (BOOTREQUEST) in the first octet or are not valid BOOTP packets (e.g., too short, invalid field in packet header).")
_CBootpHCCountReplies_Type = Counter64
_CBootpHCCountReplies_Object = MibScalar
cBootpHCCountReplies = _CBootpHCCountReplies_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 8, 3),
    _CBootpHCCountReplies_Type()
)
cBootpHCCountReplies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cBootpHCCountReplies.setStatus("current")
if mibBuilder.loadTexts:
    cBootpHCCountReplies.setReference("RFC-2131.")
if mibBuilder.loadTexts:
    cBootpHCCountReplies.setDescription("The number of packets sent that contain a Message Type of 2 (BOOTREPLY) in the first octet and do not contain option number 53 (DHCP Message Type) in the options.")
_CBootpHCCountDropUnknownClients_Type = Counter64
_CBootpHCCountDropUnknownClients_Object = MibScalar
cBootpHCCountDropUnknownClients = _CBootpHCCountDropUnknownClients_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 8, 4),
    _CBootpHCCountDropUnknownClients_Type()
)
cBootpHCCountDropUnknownClients.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cBootpHCCountDropUnknownClients.setStatus("current")
if mibBuilder.loadTexts:
    cBootpHCCountDropUnknownClients.setDescription("The number of BOOTP packets dropped due to the server not recognizing or not providing service to the hardware address received in the incoming packet.")
_CBootpHCCountDropNotServingSubnet_Type = Counter64
_CBootpHCCountDropNotServingSubnet_Object = MibScalar
cBootpHCCountDropNotServingSubnet = _CBootpHCCountDropNotServingSubnet_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 8, 5),
    _CBootpHCCountDropNotServingSubnet_Type()
)
cBootpHCCountDropNotServingSubnet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cBootpHCCountDropNotServingSubnet.setStatus("current")
if mibBuilder.loadTexts:
    cBootpHCCountDropNotServingSubnet.setDescription("The number of BOOTP packets dropped due to the server not being configured or not otherwise able to serve addresses on the subnet from which this message was received.")
_CDhcpv4HCCounters_ObjectIdentity = ObjectIdentity
cDhcpv4HCCounters = _CDhcpv4HCCounters_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 9)
)
if mibBuilder.loadTexts:
    cDhcpv4HCCounters.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4HCCounters.setDescription("Group of high capacity objects that count various DHCPv4 events.")
_CDhcpv4HCCountDiscovers_Type = Counter64
_CDhcpv4HCCountDiscovers_Object = MibScalar
cDhcpv4HCCountDiscovers = _CDhcpv4HCCountDiscovers_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 9, 1),
    _CDhcpv4HCCountDiscovers_Type()
)
cDhcpv4HCCountDiscovers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4HCCountDiscovers.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4HCCountDiscovers.setReference("RFC2131; RFC2132, section 9.6.")
if mibBuilder.loadTexts:
    cDhcpv4HCCountDiscovers.setDescription("The number of DHCPDISCOVER (option 53 with value 1) packets received.")
_CDhcpv4HCCountOffers_Type = Counter64
_CDhcpv4HCCountOffers_Object = MibScalar
cDhcpv4HCCountOffers = _CDhcpv4HCCountOffers_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 9, 2),
    _CDhcpv4HCCountOffers_Type()
)
cDhcpv4HCCountOffers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4HCCountOffers.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4HCCountOffers.setReference("RFC2131; RFC2132, section 9.6.")
if mibBuilder.loadTexts:
    cDhcpv4HCCountOffers.setDescription("The number of DHCPOFFER (option 53 with value 2) packets sent.")
_CDhcpv4HCCountRequests_Type = Counter64
_CDhcpv4HCCountRequests_Object = MibScalar
cDhcpv4HCCountRequests = _CDhcpv4HCCountRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 9, 3),
    _CDhcpv4HCCountRequests_Type()
)
cDhcpv4HCCountRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4HCCountRequests.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4HCCountRequests.setReference("RFC2131; RFC2132, section 9.6.")
if mibBuilder.loadTexts:
    cDhcpv4HCCountRequests.setDescription("The number of DHCPREQUEST (option 53 with value 3) packets received.")
_CDhcpv4HCCountDeclines_Type = Counter64
_CDhcpv4HCCountDeclines_Object = MibScalar
cDhcpv4HCCountDeclines = _CDhcpv4HCCountDeclines_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 9, 4),
    _CDhcpv4HCCountDeclines_Type()
)
cDhcpv4HCCountDeclines.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4HCCountDeclines.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4HCCountDeclines.setReference("RFC2131; RFC2132, section 9.6.")
if mibBuilder.loadTexts:
    cDhcpv4HCCountDeclines.setDescription("The number of DHCPDECLINE (option 53 with value 4) packets received.")
_CDhcpv4HCCountAcks_Type = Counter64
_CDhcpv4HCCountAcks_Object = MibScalar
cDhcpv4HCCountAcks = _CDhcpv4HCCountAcks_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 9, 5),
    _CDhcpv4HCCountAcks_Type()
)
cDhcpv4HCCountAcks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4HCCountAcks.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4HCCountAcks.setReference("RFC2131; RFC2132, section 9.6.")
if mibBuilder.loadTexts:
    cDhcpv4HCCountAcks.setDescription("The number of DHCPACK (option 53 with value 5) packets sent.")
_CDhcpv4HCCountNaks_Type = Counter64
_CDhcpv4HCCountNaks_Object = MibScalar
cDhcpv4HCCountNaks = _CDhcpv4HCCountNaks_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 9, 6),
    _CDhcpv4HCCountNaks_Type()
)
cDhcpv4HCCountNaks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4HCCountNaks.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4HCCountNaks.setReference("RFC2131; RFC2132, section 9.6.")
if mibBuilder.loadTexts:
    cDhcpv4HCCountNaks.setDescription("The number of DHCPNACK (option 53 with value 6) packets sent.")
_CDhcpv4HCCountReleases_Type = Counter64
_CDhcpv4HCCountReleases_Object = MibScalar
cDhcpv4HCCountReleases = _CDhcpv4HCCountReleases_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 9, 7),
    _CDhcpv4HCCountReleases_Type()
)
cDhcpv4HCCountReleases.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4HCCountReleases.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4HCCountReleases.setReference("RFC2131; RFC2132, section 9.6.")
if mibBuilder.loadTexts:
    cDhcpv4HCCountReleases.setDescription("The number of DHCPRELEASE (option 53 with value 7) packets received.")
_CDhcpv4HCCountInforms_Type = Counter64
_CDhcpv4HCCountInforms_Object = MibScalar
cDhcpv4HCCountInforms = _CDhcpv4HCCountInforms_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 9, 8),
    _CDhcpv4HCCountInforms_Type()
)
cDhcpv4HCCountInforms.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4HCCountInforms.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4HCCountInforms.setReference("RFC2131; RFC2132, section 9.6.")
if mibBuilder.loadTexts:
    cDhcpv4HCCountInforms.setDescription("The number of DHCPINFORM (option 53 with value 8) packets received.")
_CDhcpv4HCCountForcedRenews_Type = Counter64
_CDhcpv4HCCountForcedRenews_Object = MibScalar
cDhcpv4HCCountForcedRenews = _CDhcpv4HCCountForcedRenews_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 9, 9),
    _CDhcpv4HCCountForcedRenews_Type()
)
cDhcpv4HCCountForcedRenews.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4HCCountForcedRenews.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4HCCountForcedRenews.setReference("RFC 3203, DHCP reconfigure extension.")
if mibBuilder.loadTexts:
    cDhcpv4HCCountForcedRenews.setDescription("The number of DHCPFORCERENEW (option 53 with value 9) packets sent.")
_CDhcpv4HCCountInvalids_Type = Counter64
_CDhcpv4HCCountInvalids_Object = MibScalar
cDhcpv4HCCountInvalids = _CDhcpv4HCCountInvalids_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 9, 10),
    _CDhcpv4HCCountInvalids_Type()
)
cDhcpv4HCCountInvalids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4HCCountInvalids.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4HCCountInvalids.setDescription("The number of DHCP packets received whose DHCP message type (i.e., option number 53) is not understood or handled by the server.")
_CDhcpv4HCCountDropUnknownClient_Type = Counter64
_CDhcpv4HCCountDropUnknownClient_Object = MibScalar
cDhcpv4HCCountDropUnknownClient = _CDhcpv4HCCountDropUnknownClient_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 9, 11),
    _CDhcpv4HCCountDropUnknownClient_Type()
)
cDhcpv4HCCountDropUnknownClient.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4HCCountDropUnknownClient.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4HCCountDropUnknownClient.setDescription("The number of DHCP packets dropped due to the server not recognizing or not providing service to the client-id and/or hardware address received in the incoming packet.")
_CDhcpv4HCCountDropNotServingSubnet_Type = Counter64
_CDhcpv4HCCountDropNotServingSubnet_Object = MibScalar
cDhcpv4HCCountDropNotServingSubnet = _CDhcpv4HCCountDropNotServingSubnet_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 1, 9, 12),
    _CDhcpv4HCCountDropNotServingSubnet_Type()
)
cDhcpv4HCCountDropNotServingSubnet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDhcpv4HCCountDropNotServingSubnet.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4HCCountDropNotServingSubnet.setDescription("The number of DHCP packets dropped due to the server not being configured or not otherwise able to serve addresses on the subnet from which this message was received.")
_CiscoIetfDhcpv4SrvMIBConform_ObjectIdentity = ObjectIdentity
ciscoIetfDhcpv4SrvMIBConform = _CiscoIetfDhcpv4SrvMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 2)
)
_CDhcpv4SrvCompliances_ObjectIdentity = ObjectIdentity
cDhcpv4SrvCompliances = _CDhcpv4SrvCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 2, 1)
)
_CDhcpv4SrvGroups_ObjectIdentity = ObjectIdentity
cDhcpv4SrvGroups = _CDhcpv4SrvGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 2, 2)
)

# Managed Objects groups

cDhcpv4SrvSystemObjects = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 2, 2, 1)
)
cDhcpv4SrvSystemObjects.setObjects(
      *(("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4SrvSystemDescr"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4SrvSystemObjectID"))
)
if mibBuilder.loadTexts:
    cDhcpv4SrvSystemObjects.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4SrvSystemObjects.setDescription("Objects belonging to the cDhcpv4SrvSystemObjects group.")

cBootpCountersGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 2, 2, 2)
)
cBootpCountersGroup.setObjects(
      *(("CISCO-IETF-DHCP-SERVER-MIB", "cBootpCountRequests"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cBootpCountInvalids"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cBootpCountReplies"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cBootpCountDropUnknownClients"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cBootpCountDropNotServingSubnet"))
)
if mibBuilder.loadTexts:
    cBootpCountersGroup.setStatus("current")
if mibBuilder.loadTexts:
    cBootpCountersGroup.setDescription("Objects belonging to the cBootpBountersGroup.")

cDhcpv4CounterObjects = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 2, 2, 3)
)
cDhcpv4CounterObjects.setObjects(
      *(("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4CountDiscovers"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4CountOffers"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4CountRequests"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4CountDeclines"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4CountAcks"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4CountNaks"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4CountReleases"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4CountInforms"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4CountInvalids"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4CountDropUnknownClient"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4CountDropNotServingSubnet"))
)
if mibBuilder.loadTexts:
    cDhcpv4CounterObjects.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4CounterObjects.setDescription("Objects belonging to the cDhcpv4CounterObjects group.")

cBootpHCCountersGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 2, 2, 4)
)
cBootpHCCountersGroup.setObjects(
      *(("CISCO-IETF-DHCP-SERVER-MIB", "cBootpHCCountRequests"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cBootpHCCountInvalids"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cBootpHCCountReplies"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cBootpHCCountDropUnknownClients"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cBootpHCCountDropNotServingSubnet"))
)
if mibBuilder.loadTexts:
    cBootpHCCountersGroup.setStatus("current")
if mibBuilder.loadTexts:
    cBootpHCCountersGroup.setDescription("Objects belonging to the cBootpHCCountersGroup.")

cDhcpv4HCCounterObjects = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 2, 2, 5)
)
cDhcpv4HCCounterObjects.setObjects(
      *(("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4HCCountDiscovers"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4HCCountOffers"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4HCCountRequests"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4HCCountDeclines"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4HCCountAcks"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4HCCountNaks"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4HCCountReleases"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4HCCountInforms"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4HCCountForcedRenews"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4HCCountInvalids"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4HCCountDropUnknownClient"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4HCCountDropNotServingSubnet"))
)
if mibBuilder.loadTexts:
    cDhcpv4HCCounterObjects.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4HCCounterObjects.setDescription("Objects belonging to the cDhcpv4HCCounterObjects group.")

cDhcpv4ServerSharedNetObjects = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 2, 2, 6)
)
cDhcpv4ServerSharedNetObjects.setObjects(
      *(("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerSharedNetFreeAddrLowThreshold"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerSharedNetFreeAddrHighThreshold"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerSharedNetFreeAddresses"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerSharedNetReservedAddresses"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerSharedNetTotalAddresses"))
)
if mibBuilder.loadTexts:
    cDhcpv4ServerSharedNetObjects.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerSharedNetObjects.setDescription("Objects belonging to the cDhcpv4ServerSharedNetObjects group.")

cDhcpv4ServerSubnetObjects = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 2, 2, 7)
)
cDhcpv4ServerSubnetObjects.setObjects(
      *(("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerSubnetMask"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerSubnetSharedNetworkName"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerSubnetFreeAddrLowThreshold"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerSubnetFreeAddrHighThreshold"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerSubnetFreeAddresses"))
)
if mibBuilder.loadTexts:
    cDhcpv4ServerSubnetObjects.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerSubnetObjects.setDescription("Objects belonging to the cDhcpv4ServerSubnetObjects group.")

cDhcpv4ServerRangeObjects = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 2, 2, 8)
)
cDhcpv4ServerRangeObjects.setObjects(
      *(("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerRangeSubnetMask"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerRangeInUse"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerRangeOutstandingOffers"))
)
if mibBuilder.loadTexts:
    cDhcpv4ServerRangeObjects.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerRangeObjects.setDescription("Objects belonging to the cDhcpv4ServerRangeObjects group.")

cDhcpv4ServerClientObjects = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 2, 2, 9)
)
cDhcpv4ServerClientObjects.setObjects(
      *(("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerClientSubnetMask"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerClientRange"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerClientLeaseType"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerClientTimeRemaining"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerClientAllowedProtocol"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerClientServedProtocol"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerClientPhysicalAddress"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerClientClientId"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerClientHostName"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerClientDomainName"))
)
if mibBuilder.loadTexts:
    cDhcpv4ServerClientObjects.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerClientObjects.setDescription("Objects belonging to the cDhcpv4ServerClientObjects group.")

cDhcpv4ServerNotifyObjectsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 2, 2, 10)
)
cDhcpv4ServerNotifyObjectsGroup.setObjects(
      *(("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerNotifyDuplicateIpAddr"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerNotifyDuplicateMac"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerNotifyClientOrServerDetected"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerNotifyServerStart"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerNotifyServerStop"))
)
if mibBuilder.loadTexts:
    cDhcpv4ServerNotifyObjectsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cDhcpv4ServerNotifyObjectsGroup.setDescription("Objects belonging to the cDhcpv4ServerNotifyObjects group.")


# Notification objects

cDhcpv4ServerFreeAddressLow = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 0, 2, 0, 1)
)
cDhcpv4ServerFreeAddressLow.setObjects(
      *(("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerSharedNetFreeAddrLowThreshold"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerSharedNetFreeAddresses"))
)
if mibBuilder.loadTexts:
    cDhcpv4ServerFreeAddressLow.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cDhcpv4ServerFreeAddressLow.setDescription("This notification signifies that the number of available IPv4 addresses for a particular shared network has fallen below the value of cDhcpv4ServerSharedNetFreeAddrLowThreshold for that shared network.")

cDhcpv4ServerFreeAddressHigh = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 0, 2, 0, 2)
)
cDhcpv4ServerFreeAddressHigh.setObjects(
      *(("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerSharedNetFreeAddrHighThreshold"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerSharedNetFreeAddresses"))
)
if mibBuilder.loadTexts:
    cDhcpv4ServerFreeAddressHigh.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cDhcpv4ServerFreeAddressHigh.setDescription("This notification signifies that the number of available IPv4 addresses for a particular shared network has risen above the value of cDhcpv4ServerSharedNetFreeAddrHighThreshold for that shared network.")

cDhcpv4ServerStartTime = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 0, 2, 0, 3)
)
cDhcpv4ServerStartTime.setObjects(
    ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerNotifyServerStart")
)
if mibBuilder.loadTexts:
    cDhcpv4ServerStartTime.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cDhcpv4ServerStartTime.setDescription("This notification signifies that the server of the specified type has started on the host from which this notification has been sent.")

cDhcpv4ServerStopTime = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 0, 2, 0, 4)
)
cDhcpv4ServerStopTime.setObjects(
    ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerNotifyServerStop")
)
if mibBuilder.loadTexts:
    cDhcpv4ServerStopTime.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cDhcpv4ServerStopTime.setDescription("This notification signifies that the server of the specified type has stopped normally on the host from which this notification has been sent.")

cDhcpv4ServerDuplicateAddress = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 0, 2, 0, 5)
)
cDhcpv4ServerDuplicateAddress.setObjects(
      *(("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerNotifyDuplicateIpAddr"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerNotifyDuplicateMac"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerNotifyClientOrServerDetected"))
)
if mibBuilder.loadTexts:
    cDhcpv4ServerDuplicateAddress.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cDhcpv4ServerDuplicateAddress.setDescription("This notification signifies that a duplicate IPv4 address has been detected. The DHCP server can detect this condition through the ping-before-offer mechanism. Alternatively, the client may have sent a DHCPDECLINE back to the server; this is assumed to be the result of the client detecting that the address was in use. In either case, the DHCP server marks the IPv4 address as unavailable for leasing to clients. The cDhcpv4ServerNotifyClientOrServerDetected object indicates whether the client or server detected this condition.")


# Notifications groups

cDhcpv4ServerNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 2, 2, 11)
)
cDhcpv4ServerNotificationsGroup.setObjects(
      *(("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerFreeAddressLow"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerFreeAddressHigh"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerStartTime"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerStopTime"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerDuplicateAddress"))
)
if mibBuilder.loadTexts:
    cDhcpv4ServerNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cDhcpv4ServerNotificationsGroup.setDescription("Notifications belonging to the cDhcpv4ServerNotifications group.")


# Agent capabilities


# Module compliance

cDhcpv4SrvCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 2, 1, 1)
)
cDhcpv4SrvCompliance.setObjects(
      *(("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4SrvSystemObjects"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cBootpCountersGroup"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4CounterObjects"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cBootpHCCountersGroup"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4HCCounterObjects"))
)
if mibBuilder.loadTexts:
    cDhcpv4SrvCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cDhcpv4SrvCompliance.setDescription("This group describes the requirements for conformance to the DHCP Server MIB. A DHCPv4 server implementation is only required to support IPv4 addresses.")

cDhcpv4SrvComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 102, 2, 1, 2)
)
cDhcpv4SrvComplianceRev1.setObjects(
      *(("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4SrvSystemObjects"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cBootpCountersGroup"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4CounterObjects"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cBootpHCCountersGroup"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4HCCounterObjects"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerSharedNetObjects"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerSubnetObjects"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerRangeObjects"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerClientObjects"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerNotifyObjectsGroup"),
        ("CISCO-IETF-DHCP-SERVER-MIB", "cDhcpv4ServerNotificationsGroup"))
)
if mibBuilder.loadTexts:
    cDhcpv4SrvComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cDhcpv4SrvComplianceRev1.setDescription("This group describes the requirements for conformance to the DHCP Server MIB. A DHCPv4 server implementation is only required to support IPv4 addresses.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IETF-DHCP-SERVER-MIB",
    **{"CDhcpv4PhysicalAddress": CDhcpv4PhysicalAddress,
       "ciscoIetfDhcpSrvMIB": ciscoIetfDhcpSrvMIB,
       "ciscoIetfDhcpv4SrvMIBNotifs": ciscoIetfDhcpv4SrvMIBNotifs,
       "cDhcpv4ServerNotificationPrefix": cDhcpv4ServerNotificationPrefix,
       "cDhcpv4ServerNotifications": cDhcpv4ServerNotifications,
       "cDhcpv4ServerFreeAddressLow": cDhcpv4ServerFreeAddressLow,
       "cDhcpv4ServerFreeAddressHigh": cDhcpv4ServerFreeAddressHigh,
       "cDhcpv4ServerStartTime": cDhcpv4ServerStartTime,
       "cDhcpv4ServerStopTime": cDhcpv4ServerStopTime,
       "cDhcpv4ServerDuplicateAddress": cDhcpv4ServerDuplicateAddress,
       "ciscoIetfDhcpv4SrvMIBObjects": ciscoIetfDhcpv4SrvMIBObjects,
       "cDhcpv4SrvSystem": cDhcpv4SrvSystem,
       "cDhcpv4SrvSystemDescr": cDhcpv4SrvSystemDescr,
       "cDhcpv4SrvSystemObjectID": cDhcpv4SrvSystemObjectID,
       "cBootpCounters": cBootpCounters,
       "cBootpCountRequests": cBootpCountRequests,
       "cBootpCountInvalids": cBootpCountInvalids,
       "cBootpCountReplies": cBootpCountReplies,
       "cBootpCountDropUnknownClients": cBootpCountDropUnknownClients,
       "cBootpCountDropNotServingSubnet": cBootpCountDropNotServingSubnet,
       "cDhcpv4Counters": cDhcpv4Counters,
       "cDhcpv4CountDiscovers": cDhcpv4CountDiscovers,
       "cDhcpv4CountOffers": cDhcpv4CountOffers,
       "cDhcpv4CountRequests": cDhcpv4CountRequests,
       "cDhcpv4CountDeclines": cDhcpv4CountDeclines,
       "cDhcpv4CountAcks": cDhcpv4CountAcks,
       "cDhcpv4CountNaks": cDhcpv4CountNaks,
       "cDhcpv4CountReleases": cDhcpv4CountReleases,
       "cDhcpv4CountInforms": cDhcpv4CountInforms,
       "cDhcpv4CountInvalids": cDhcpv4CountInvalids,
       "cDhcpv4CountDropUnknownClient": cDhcpv4CountDropUnknownClient,
       "cDhcpv4CountDropNotServingSubnet": cDhcpv4CountDropNotServingSubnet,
       "cDhcpv4SrvConfiguration": cDhcpv4SrvConfiguration,
       "cDhcpv4ServerSharedNetTable": cDhcpv4ServerSharedNetTable,
       "cDhcpv4ServerSharedNetEntry": cDhcpv4ServerSharedNetEntry,
       "cDhcpv4ServerSharedNetName": cDhcpv4ServerSharedNetName,
       "cDhcpv4ServerSharedNetFreeAddrLowThreshold": cDhcpv4ServerSharedNetFreeAddrLowThreshold,
       "cDhcpv4ServerSharedNetFreeAddrHighThreshold": cDhcpv4ServerSharedNetFreeAddrHighThreshold,
       "cDhcpv4ServerSharedNetFreeAddresses": cDhcpv4ServerSharedNetFreeAddresses,
       "cDhcpv4ServerSharedNetReservedAddresses": cDhcpv4ServerSharedNetReservedAddresses,
       "cDhcpv4ServerSharedNetTotalAddresses": cDhcpv4ServerSharedNetTotalAddresses,
       "cDhcpv4ServerSubnetTable": cDhcpv4ServerSubnetTable,
       "cDhcpv4ServerSubnetEntry": cDhcpv4ServerSubnetEntry,
       "cDhcpv4ServerSubnetAddress": cDhcpv4ServerSubnetAddress,
       "cDhcpv4ServerSubnetMask": cDhcpv4ServerSubnetMask,
       "cDhcpv4ServerSubnetSharedNetworkName": cDhcpv4ServerSubnetSharedNetworkName,
       "cDhcpv4ServerSubnetFreeAddrLowThreshold": cDhcpv4ServerSubnetFreeAddrLowThreshold,
       "cDhcpv4ServerSubnetFreeAddrHighThreshold": cDhcpv4ServerSubnetFreeAddrHighThreshold,
       "cDhcpv4ServerSubnetFreeAddresses": cDhcpv4ServerSubnetFreeAddresses,
       "cDhcpv4ServerRangeTable": cDhcpv4ServerRangeTable,
       "cDhcpv4ServerRangeEntry": cDhcpv4ServerRangeEntry,
       "cDhcpv4ServerRangeStartAddress": cDhcpv4ServerRangeStartAddress,
       "cDhcpv4ServerRangeEndAddress": cDhcpv4ServerRangeEndAddress,
       "cDhcpv4ServerRangeSubnetMask": cDhcpv4ServerRangeSubnetMask,
       "cDhcpv4ServerRangeInUse": cDhcpv4ServerRangeInUse,
       "cDhcpv4ServerRangeOutstandingOffers": cDhcpv4ServerRangeOutstandingOffers,
       "cDhcpv4ServerClientTable": cDhcpv4ServerClientTable,
       "cDhcpv4ServerClientEntry": cDhcpv4ServerClientEntry,
       "cDhcpv4ServerClient": cDhcpv4ServerClient,
       "cDhcpv4ServerClientSubnetMask": cDhcpv4ServerClientSubnetMask,
       "cDhcpv4ServerClientRange": cDhcpv4ServerClientRange,
       "cDhcpv4ServerClientLeaseType": cDhcpv4ServerClientLeaseType,
       "cDhcpv4ServerClientTimeRemaining": cDhcpv4ServerClientTimeRemaining,
       "cDhcpv4ServerClientAllowedProtocol": cDhcpv4ServerClientAllowedProtocol,
       "cDhcpv4ServerClientServedProtocol": cDhcpv4ServerClientServedProtocol,
       "cDhcpv4ServerClientPhysicalAddress": cDhcpv4ServerClientPhysicalAddress,
       "cDhcpv4ServerClientClientId": cDhcpv4ServerClientClientId,
       "cDhcpv4ServerClientHostName": cDhcpv4ServerClientHostName,
       "cDhcpv4ServerClientDomainName": cDhcpv4ServerClientDomainName,
       "cDhcpv4ServerNotifyObjects": cDhcpv4ServerNotifyObjects,
       "cDhcpv4ServerNotifyDuplicateIpAddr": cDhcpv4ServerNotifyDuplicateIpAddr,
       "cDhcpv4ServerNotifyDuplicateMac": cDhcpv4ServerNotifyDuplicateMac,
       "cDhcpv4ServerNotifyClientOrServerDetected": cDhcpv4ServerNotifyClientOrServerDetected,
       "cDhcpv4ServerNotifyServerStart": cDhcpv4ServerNotifyServerStart,
       "cDhcpv4ServerNotifyServerStop": cDhcpv4ServerNotifyServerStop,
       "cBootpHCCounters": cBootpHCCounters,
       "cBootpHCCountRequests": cBootpHCCountRequests,
       "cBootpHCCountInvalids": cBootpHCCountInvalids,
       "cBootpHCCountReplies": cBootpHCCountReplies,
       "cBootpHCCountDropUnknownClients": cBootpHCCountDropUnknownClients,
       "cBootpHCCountDropNotServingSubnet": cBootpHCCountDropNotServingSubnet,
       "cDhcpv4HCCounters": cDhcpv4HCCounters,
       "cDhcpv4HCCountDiscovers": cDhcpv4HCCountDiscovers,
       "cDhcpv4HCCountOffers": cDhcpv4HCCountOffers,
       "cDhcpv4HCCountRequests": cDhcpv4HCCountRequests,
       "cDhcpv4HCCountDeclines": cDhcpv4HCCountDeclines,
       "cDhcpv4HCCountAcks": cDhcpv4HCCountAcks,
       "cDhcpv4HCCountNaks": cDhcpv4HCCountNaks,
       "cDhcpv4HCCountReleases": cDhcpv4HCCountReleases,
       "cDhcpv4HCCountInforms": cDhcpv4HCCountInforms,
       "cDhcpv4HCCountForcedRenews": cDhcpv4HCCountForcedRenews,
       "cDhcpv4HCCountInvalids": cDhcpv4HCCountInvalids,
       "cDhcpv4HCCountDropUnknownClient": cDhcpv4HCCountDropUnknownClient,
       "cDhcpv4HCCountDropNotServingSubnet": cDhcpv4HCCountDropNotServingSubnet,
       "ciscoIetfDhcpv4SrvMIBConform": ciscoIetfDhcpv4SrvMIBConform,
       "cDhcpv4SrvCompliances": cDhcpv4SrvCompliances,
       "cDhcpv4SrvCompliance": cDhcpv4SrvCompliance,
       "cDhcpv4SrvComplianceRev1": cDhcpv4SrvComplianceRev1,
       "cDhcpv4SrvGroups": cDhcpv4SrvGroups,
       "cDhcpv4SrvSystemObjects": cDhcpv4SrvSystemObjects,
       "cBootpCountersGroup": cBootpCountersGroup,
       "cDhcpv4CounterObjects": cDhcpv4CounterObjects,
       "cBootpHCCountersGroup": cBootpHCCountersGroup,
       "cDhcpv4HCCounterObjects": cDhcpv4HCCounterObjects,
       "cDhcpv4ServerSharedNetObjects": cDhcpv4ServerSharedNetObjects,
       "cDhcpv4ServerSubnetObjects": cDhcpv4ServerSubnetObjects,
       "cDhcpv4ServerRangeObjects": cDhcpv4ServerRangeObjects,
       "cDhcpv4ServerClientObjects": cDhcpv4ServerClientObjects,
       "cDhcpv4ServerNotifyObjectsGroup": cDhcpv4ServerNotifyObjectsGroup,
       "cDhcpv4ServerNotificationsGroup": cDhcpv4ServerNotificationsGroup}
)
