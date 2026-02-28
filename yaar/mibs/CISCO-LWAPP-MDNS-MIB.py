# SNMP MIB module (CISCO-LWAPP-MDNS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-LWAPP-MDNS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:45:52 2026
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

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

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
 MacAddress,
 PhysAddress,
 RowStatus,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoLwappMdnsMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 842)
)
if mibBuilder.loadTexts:
    ciscoLwappMdnsMIB.setRevisions(
        ("2017-04-27 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoLwappMdnsMIB.setLastUpdated("201704270000Z")
if mibBuilder.loadTexts:
    ciscoLwappMdnsMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoLwappMdnsMIB.setContactInfo("Cisco Systems, Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS Email: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoLwappMdnsMIB.setDescription("Multicast DNS (mDNS) is a way of using familiar Domain Name System (DNS) programming interfaces, packet formats and operating, without configuring a conventional DNS server. It is useful in small networks without a DNS server, but can also work in environments beside a DNS server. mDNS functionality is provided using IP multicast over User Datagram Protocol (UDP). GLOSSARY Access Point ( AP ) An entity that contains an 802.11 medium access control ( MAC ) and physical layer ( PHY ) interface and provides access to the distribution services via the wireless medium for associated clients. LWAPP APs encapsulate all the 802.11 frames in LWAPP frames and sends it to the controller to which it is logically connected to. Central Controller ( CC ) The central entity that terminates the LWAPP protocol tunnel from the LWAPP APs. Throughout this MIB, this entity also referred to as 'controller'. Light Weight Access Point Protocol ( LWAPP ) This is a generic protocol that defines the communication between the Access Points and the controllers. Mobile Node ( MN ) A roaming 802.11 wireless device in a wireless network associated with an access point. Application Visibility and Control (AVC) The AVC solution is a suite of services that provides application-level classification, monitoring and traffic control.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoLwappMdnsMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoLwappMdnsMIBNotifs = _CiscoLwappMdnsMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 0)
)
_CiscoLwappMdnsMIBObjects_ObjectIdentity = ObjectIdentity
ciscoLwappMdnsMIBObjects = _CiscoLwappMdnsMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1)
)
_ClMdnsConfigObjects_ObjectIdentity = ObjectIdentity
clMdnsConfigObjects = _ClMdnsConfigObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1)
)
_ClMdnsGlobalConfig_ObjectIdentity = ObjectIdentity
clMdnsGlobalConfig = _ClMdnsGlobalConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 1)
)


class _ClMdnsSnoopingEnabled_Type(TruthValue):
    """Custom type clMdnsSnoopingEnabled based on TruthValue"""
    defaultValue = 2


_ClMdnsSnoopingEnabled_Type.__name__ = "TruthValue"
_ClMdnsSnoopingEnabled_Object = MibScalar
clMdnsSnoopingEnabled = _ClMdnsSnoopingEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 1, 1),
    _ClMdnsSnoopingEnabled_Type()
)
clMdnsSnoopingEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clMdnsSnoopingEnabled.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsSnoopingEnabled.setDescription("This object specifies whether mDNS snooping is enabled or disabled on controller. A value of 'true' indicates that mDNS Snooping is enabled. A value of 'false' indicates that mDNS Snooping is disabled.")


class _ClMdnsQueryInterval_Type(Unsigned32):
    """Custom type clMdnsQueryInterval based on Unsigned32"""
    defaultValue = 15


_ClMdnsQueryInterval_Type.__name__ = "Unsigned32"
_ClMdnsQueryInterval_Object = MibScalar
clMdnsQueryInterval = _ClMdnsQueryInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 1, 2),
    _ClMdnsQueryInterval_Type()
)
clMdnsQueryInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clMdnsQueryInterval.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsQueryInterval.setUnits("minutes")
if mibBuilder.loadTexts:
    clMdnsQueryInterval.setDescription("This object specifies the mDNS query interval. To set this value, clMdnsSnoopingEnabled must be set to true.")
_ClMdnsMasterServiceTable_Object = MibTable
clMdnsMasterServiceTable = _ClMdnsMasterServiceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 2)
)
if mibBuilder.loadTexts:
    clMdnsMasterServiceTable.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsMasterServiceTable.setDescription("This table represents the configuration of all the mDNS services supported on WLC.")
_ClMdnsMasterServiceEntry_Object = MibTableRow
clMdnsMasterServiceEntry = _ClMdnsMasterServiceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 2, 1)
)
clMdnsMasterServiceEntry.setIndexNames(
    (0, "CISCO-LWAPP-MDNS-MIB", "clMdnsServiceName"),
)
if mibBuilder.loadTexts:
    clMdnsMasterServiceEntry.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsMasterServiceEntry.setDescription("Each entry in the clMdnsMasterServiceTable represents the configuration for mDNS servies on WLC.")
_ClMdnsServiceName_Type = SnmpAdminString
_ClMdnsServiceName_Object = MibTableColumn
clMdnsServiceName = _ClMdnsServiceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 2, 1, 1),
    _ClMdnsServiceName_Type()
)
clMdnsServiceName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clMdnsServiceName.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsServiceName.setDescription("This object represents the name of the mDNS service added on controller.")
_ClMdnsServiceString_Type = SnmpAdminString
_ClMdnsServiceString_Object = MibTableColumn
clMdnsServiceString = _ClMdnsServiceString_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 2, 1, 2),
    _ClMdnsServiceString_Type()
)
clMdnsServiceString.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clMdnsServiceString.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsServiceString.setDescription("This object specifies the service string defined for the mDNS service added on controller.")


class _ClMdnsServiceQueryStatus_Type(TruthValue):
    """Custom type clMdnsServiceQueryStatus based on TruthValue"""
    defaultValue = 2


_ClMdnsServiceQueryStatus_Type.__name__ = "TruthValue"
_ClMdnsServiceQueryStatus_Object = MibTableColumn
clMdnsServiceQueryStatus = _ClMdnsServiceQueryStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 2, 1, 3),
    _ClMdnsServiceQueryStatus_Type()
)
clMdnsServiceQueryStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clMdnsServiceQueryStatus.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsServiceQueryStatus.setDescription("This object specifies whether the service provided by mDNS services, will be queried by WLC. A value of 'true' indicates that WLC queries services provided by mDNS. A value of 'false' indicates that WLC don't query services provided by mDNS.")
_ClMdnsServiceRowStatus_Type = RowStatus
_ClMdnsServiceRowStatus_Object = MibTableColumn
clMdnsServiceRowStatus = _ClMdnsServiceRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 2, 1, 4),
    _ClMdnsServiceRowStatus_Type()
)
clMdnsServiceRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clMdnsServiceRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsServiceRowStatus.setDescription("This is the status column for this row and is used to create and delete specific instances of rows in this table.")
_ClMdnsProfileTable_Object = MibTable
clMdnsProfileTable = _ClMdnsProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 3)
)
if mibBuilder.loadTexts:
    clMdnsProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsProfileTable.setDescription("This table represents the configuration of all the mDNS profiles on WLC.")
_ClMdnsProfileEntry_Object = MibTableRow
clMdnsProfileEntry = _ClMdnsProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 3, 1)
)
clMdnsProfileEntry.setIndexNames(
    (0, "CISCO-LWAPP-MDNS-MIB", "clMdnsProfileName"),
)
if mibBuilder.loadTexts:
    clMdnsProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsProfileEntry.setDescription("Each entry corresponds to mDNS profiles, indicated by clMdnsProfileName.")
_ClMdnsProfileName_Type = SnmpAdminString
_ClMdnsProfileName_Object = MibTableColumn
clMdnsProfileName = _ClMdnsProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 3, 1, 1),
    _ClMdnsProfileName_Type()
)
clMdnsProfileName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clMdnsProfileName.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsProfileName.setDescription("This object represents the name of the mDNS profile added on controller.")
_ClMdnsProfileRowStatus_Type = RowStatus
_ClMdnsProfileRowStatus_Object = MibTableColumn
clMdnsProfileRowStatus = _ClMdnsProfileRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 3, 1, 2),
    _ClMdnsProfileRowStatus_Type()
)
clMdnsProfileRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clMdnsProfileRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsProfileRowStatus.setDescription("This is the status column for this row and is used to create and delete specific instances of rows in this table.")
_ClMdnsProfileWlanCount_Type = Unsigned32
_ClMdnsProfileWlanCount_Object = MibTableColumn
clMdnsProfileWlanCount = _ClMdnsProfileWlanCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 3, 1, 3),
    _ClMdnsProfileWlanCount_Type()
)
clMdnsProfileWlanCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clMdnsProfileWlanCount.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsProfileWlanCount.setDescription("This object represents the number of WLANs on which the profile is attached.")
_ClMdnsProfileInterfaceCount_Type = Unsigned32
_ClMdnsProfileInterfaceCount_Object = MibTableColumn
clMdnsProfileInterfaceCount = _ClMdnsProfileInterfaceCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 3, 1, 4),
    _ClMdnsProfileInterfaceCount_Type()
)
clMdnsProfileInterfaceCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clMdnsProfileInterfaceCount.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsProfileInterfaceCount.setDescription("This object represents the number of interfaces on which the profile is attached.")
_ClMdnsProfileInterfaceGrpCount_Type = Unsigned32
_ClMdnsProfileInterfaceGrpCount_Object = MibTableColumn
clMdnsProfileInterfaceGrpCount = _ClMdnsProfileInterfaceGrpCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 3, 1, 5),
    _ClMdnsProfileInterfaceGrpCount_Type()
)
clMdnsProfileInterfaceGrpCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clMdnsProfileInterfaceGrpCount.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsProfileInterfaceGrpCount.setDescription("This object represents the number of inteface groups on which the profile is attached.")
_ClMdnsProfileServiceTable_Object = MibTable
clMdnsProfileServiceTable = _ClMdnsProfileServiceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 4)
)
if mibBuilder.loadTexts:
    clMdnsProfileServiceTable.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsProfileServiceTable.setDescription("This table represents the configuration of all the services added to mDNS profiles on WLC.")
_ClMdnsProfileServiceEntry_Object = MibTableRow
clMdnsProfileServiceEntry = _ClMdnsProfileServiceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 4, 1)
)
clMdnsProfileServiceEntry.setIndexNames(
    (0, "CISCO-LWAPP-MDNS-MIB", "clMdnsProfileName"),
    (0, "CISCO-LWAPP-MDNS-MIB", "clMdnsServiceName"),
)
if mibBuilder.loadTexts:
    clMdnsProfileServiceEntry.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsProfileServiceEntry.setDescription("Each entry in the clMdnsProfileServiceTableorresponds to a service in the mDNS profile.")
_ClMdnsProfileServiceRowStatus_Type = RowStatus
_ClMdnsProfileServiceRowStatus_Object = MibTableColumn
clMdnsProfileServiceRowStatus = _ClMdnsProfileServiceRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 4, 1, 1),
    _ClMdnsProfileServiceRowStatus_Type()
)
clMdnsProfileServiceRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clMdnsProfileServiceRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsProfileServiceRowStatus.setDescription("This is the status column for this row and is used to create and delete specific instances of rows in this table.")
_ClMdnsServiceProviderTable_Object = MibTable
clMdnsServiceProviderTable = _ClMdnsServiceProviderTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 5)
)
if mibBuilder.loadTexts:
    clMdnsServiceProviderTable.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsServiceProviderTable.setDescription("This table represents the list of all the service providers who have advertised mDNS services on WLC.")
_ClMdnsServiceProviderEntry_Object = MibTableRow
clMdnsServiceProviderEntry = _ClMdnsServiceProviderEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 5, 1)
)
clMdnsServiceProviderEntry.setIndexNames(
    (0, "CISCO-LWAPP-MDNS-MIB", "clMdnsServiceName"),
    (0, "CISCO-LWAPP-MDNS-MIB", "clMdnsServiceProviderIndex"),
)
if mibBuilder.loadTexts:
    clMdnsServiceProviderEntry.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsServiceProviderEntry.setDescription("Each entry in the clMdnsServiceProviderTable corresponds to a service provider.")
_ClMdnsServiceProviderIndex_Type = Unsigned32
_ClMdnsServiceProviderIndex_Object = MibTableColumn
clMdnsServiceProviderIndex = _ClMdnsServiceProviderIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 5, 1, 1),
    _ClMdnsServiceProviderIndex_Type()
)
clMdnsServiceProviderIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clMdnsServiceProviderIndex.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsServiceProviderIndex.setDescription("This object represents the index assigned by the WLC, when a service provider entry is added.")
_ClMdnsServiceProviderMacAddress_Type = MacAddress
_ClMdnsServiceProviderMacAddress_Object = MibTableColumn
clMdnsServiceProviderMacAddress = _ClMdnsServiceProviderMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 5, 1, 2),
    _ClMdnsServiceProviderMacAddress_Type()
)
clMdnsServiceProviderMacAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clMdnsServiceProviderMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsServiceProviderMacAddress.setDescription("This object represents the hardware address of the service provider machine.")
_ClMdnsServiceProviderName_Type = SnmpAdminString
_ClMdnsServiceProviderName_Object = MibTableColumn
clMdnsServiceProviderName = _ClMdnsServiceProviderName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 5, 1, 3),
    _ClMdnsServiceProviderName_Type()
)
clMdnsServiceProviderName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clMdnsServiceProviderName.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsServiceProviderName.setDescription("This object represents the hostname assigned to the service provider machine.")
_ClMdnsServiceProviderVlan_Type = Unsigned32
_ClMdnsServiceProviderVlan_Object = MibTableColumn
clMdnsServiceProviderVlan = _ClMdnsServiceProviderVlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 5, 1, 4),
    _ClMdnsServiceProviderVlan_Type()
)
clMdnsServiceProviderVlan.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clMdnsServiceProviderVlan.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsServiceProviderVlan.setDescription("This object represents the VLAN on which the service provider is operating.")


class _ClMdnsServiceProviderType_Type(Integer32):
    """Custom type clMdnsServiceProviderType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("wireless", 1),
          ("wired", 2),
          ("both", 3))
    )


_ClMdnsServiceProviderType_Type.__name__ = "Integer32"
_ClMdnsServiceProviderType_Object = MibTableColumn
clMdnsServiceProviderType = _ClMdnsServiceProviderType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 5, 1, 5),
    _ClMdnsServiceProviderType_Type()
)
clMdnsServiceProviderType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clMdnsServiceProviderType.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsServiceProviderType.setDescription("This object represents whether the service provider is operating in a wired or wireless network. wireless - It represents that service provider is operated on wireless network. wired - It represents that service provider is operated on wired network. both - It represents that service provider is operated on both wired or wireless.")
_ClMdnsServiceProviderTtl_Type = Unsigned32
_ClMdnsServiceProviderTtl_Object = MibTableColumn
clMdnsServiceProviderTtl = _ClMdnsServiceProviderTtl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 5, 1, 6),
    _ClMdnsServiceProviderTtl_Type()
)
clMdnsServiceProviderTtl.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clMdnsServiceProviderTtl.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsServiceProviderTtl.setUnits("seconds")
if mibBuilder.loadTexts:
    clMdnsServiceProviderTtl.setDescription("This object represents the TTL (time to live) value, assigned when the service provider entry is added. The entry will be removed from the controller on expiry of TTL.")
_ClMdnsServiceProviderTimeLeft_Type = Unsigned32
_ClMdnsServiceProviderTimeLeft_Object = MibTableColumn
clMdnsServiceProviderTimeLeft = _ClMdnsServiceProviderTimeLeft_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 5, 1, 7),
    _ClMdnsServiceProviderTimeLeft_Type()
)
clMdnsServiceProviderTimeLeft.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clMdnsServiceProviderTimeLeft.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsServiceProviderTimeLeft.setUnits("seconds")
if mibBuilder.loadTexts:
    clMdnsServiceProviderTimeLeft.setDescription("This object represents the time left before the entry is removed from the controller.")
_ClMdnsDnipTable_Object = MibTable
clMdnsDnipTable = _ClMdnsDnipTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 6)
)
if mibBuilder.loadTexts:
    clMdnsDnipTable.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsDnipTable.setDescription("This table represents the list of all the domain name IP entries on WLC. These entries are learnt from the mDNS advertisements.")
_ClMdnsDnipEntry_Object = MibTableRow
clMdnsDnipEntry = _ClMdnsDnipEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 6, 1)
)
clMdnsDnipEntry.setIndexNames(
    (0, "CISCO-LWAPP-MDNS-MIB", "clMdnsDomainName"),
)
if mibBuilder.loadTexts:
    clMdnsDnipEntry.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsDnipEntry.setDescription("Each entry in the clMdnsDnipTable corresponds to a domain name IP entry.")
_ClMdnsDomainName_Type = SnmpAdminString
_ClMdnsDomainName_Object = MibTableColumn
clMdnsDomainName = _ClMdnsDomainName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 6, 1, 1),
    _ClMdnsDomainName_Type()
)
clMdnsDomainName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clMdnsDomainName.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsDomainName.setDescription("This object represents the mDNS domain name added on the controller.")
_ClMdnsDomainMacAddress_Type = MacAddress
_ClMdnsDomainMacAddress_Object = MibTableColumn
clMdnsDomainMacAddress = _ClMdnsDomainMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 6, 1, 2),
    _ClMdnsDomainMacAddress_Type()
)
clMdnsDomainMacAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clMdnsDomainMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsDomainMacAddress.setDescription("This object represents the MAC address of the service provider machine.")
_ClMdnsDomainIpAddressType_Type = InetAddressType
_ClMdnsDomainIpAddressType_Object = MibTableColumn
clMdnsDomainIpAddressType = _ClMdnsDomainIpAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 6, 1, 3),
    _ClMdnsDomainIpAddressType_Type()
)
clMdnsDomainIpAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clMdnsDomainIpAddressType.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsDomainIpAddressType.setDescription("This object represents the IP address type assigned to the domain.")
_ClMdnsDomainIpAddress_Type = InetAddress
_ClMdnsDomainIpAddress_Object = MibTableColumn
clMdnsDomainIpAddress = _ClMdnsDomainIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 6, 1, 4),
    _ClMdnsDomainIpAddress_Type()
)
clMdnsDomainIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clMdnsDomainIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsDomainIpAddress.setDescription("This object represents the IP address assigned to the domain.")
_ClMdnsDomainVlan_Type = Unsigned32
_ClMdnsDomainVlan_Object = MibTableColumn
clMdnsDomainVlan = _ClMdnsDomainVlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 6, 1, 5),
    _ClMdnsDomainVlan_Type()
)
clMdnsDomainVlan.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clMdnsDomainVlan.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsDomainVlan.setDescription("This object represents the VLAN on which the domain is operating.")


class _ClMdnsDomainType_Type(Integer32):
    """Custom type clMdnsDomainType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("wireless", 1),
          ("wired", 2),
          ("both", 3))
    )


_ClMdnsDomainType_Type.__name__ = "Integer32"
_ClMdnsDomainType_Object = MibTableColumn
clMdnsDomainType = _ClMdnsDomainType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 6, 1, 6),
    _ClMdnsDomainType_Type()
)
clMdnsDomainType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clMdnsDomainType.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsDomainType.setDescription("This object indicates whether the the Domain name IP entry is a wired or wireless or wiredGuest host. 1. wireless type indicates that IP is obtained from wireless domain. 2. wired type indicates that IP is obtained from wired domain. 3. both type indicates that IP can be obtained from wireless or wired.")
_ClMdnsDomainEntryTtl_Type = Unsigned32
_ClMdnsDomainEntryTtl_Object = MibTableColumn
clMdnsDomainEntryTtl = _ClMdnsDomainEntryTtl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 6, 1, 7),
    _ClMdnsDomainEntryTtl_Type()
)
clMdnsDomainEntryTtl.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clMdnsDomainEntryTtl.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsDomainEntryTtl.setUnits("seconds")
if mibBuilder.loadTexts:
    clMdnsDomainEntryTtl.setDescription("This object indicates the TTL (time to live)value in seconds, assigned when the domain entry is added. The entry will be removed from the controller on expiry of TTL.")
_ClMdnsDomainEntryTimeLeft_Type = Unsigned32
_ClMdnsDomainEntryTimeLeft_Object = MibTableColumn
clMdnsDomainEntryTimeLeft = _ClMdnsDomainEntryTimeLeft_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 6, 1, 8),
    _ClMdnsDomainEntryTimeLeft_Type()
)
clMdnsDomainEntryTimeLeft.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clMdnsDomainEntryTimeLeft.setStatus("current")
if mibBuilder.loadTexts:
    clMdnsDomainEntryTimeLeft.setUnits("seconds")
if mibBuilder.loadTexts:
    clMdnsDomainEntryTimeLeft.setDescription("This object indicates the time left before the entry is removed from the controller.")
_CLMdnsServiceGroupTable_Object = MibTable
cLMdnsServiceGroupTable = _CLMdnsServiceGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 7)
)
if mibBuilder.loadTexts:
    cLMdnsServiceGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cLMdnsServiceGroupTable.setDescription("The table contains the service group information. Service group contains the list of devices and location.")
_CLMdnsServiceGroupEntry_Object = MibTableRow
cLMdnsServiceGroupEntry = _CLMdnsServiceGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 7, 1)
)
cLMdnsServiceGroupEntry.setIndexNames(
    (0, "CISCO-LWAPP-MDNS-MIB", "cLMdnsServiceGroupName"),
)
if mibBuilder.loadTexts:
    cLMdnsServiceGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLMdnsServiceGroupEntry.setDescription("An entry in cLMdnsServiceGroupTable contains service group information.")


class _CLMdnsServiceGroupName_Type(OctetString):
    """Custom type cLMdnsServiceGroupName based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 256),
    )


_CLMdnsServiceGroupName_Type.__name__ = "OctetString"
_CLMdnsServiceGroupName_Object = MibTableColumn
cLMdnsServiceGroupName = _CLMdnsServiceGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 7, 1, 1),
    _CLMdnsServiceGroupName_Type()
)
cLMdnsServiceGroupName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLMdnsServiceGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cLMdnsServiceGroupName.setDescription("This object represents name of the mDNS service group and it is unique.")


class _CLMdnsServiceGroupDescription_Type(OctetString):
    """Custom type cLMdnsServiceGroupDescription based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 256),
    )


_CLMdnsServiceGroupDescription_Type.__name__ = "OctetString"
_CLMdnsServiceGroupDescription_Object = MibTableColumn
cLMdnsServiceGroupDescription = _CLMdnsServiceGroupDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 7, 1, 2),
    _CLMdnsServiceGroupDescription_Type()
)
cLMdnsServiceGroupDescription.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLMdnsServiceGroupDescription.setStatus("current")
if mibBuilder.loadTexts:
    cLMdnsServiceGroupDescription.setDescription("This object specifies the description of the mDNS service group name.")
_CLMdnsServiceGroupRowStatus_Type = RowStatus
_CLMdnsServiceGroupRowStatus_Object = MibTableColumn
cLMdnsServiceGroupRowStatus = _CLMdnsServiceGroupRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 7, 1, 3),
    _CLMdnsServiceGroupRowStatus_Type()
)
cLMdnsServiceGroupRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLMdnsServiceGroupRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLMdnsServiceGroupRowStatus.setDescription("This is the status column for this row and is used to create and delete specific instances of rows in this table.")
_CLMdnsServiceGroupDeviceMacTable_Object = MibTable
cLMdnsServiceGroupDeviceMacTable = _CLMdnsServiceGroupDeviceMacTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 8)
)
if mibBuilder.loadTexts:
    cLMdnsServiceGroupDeviceMacTable.setStatus("current")
if mibBuilder.loadTexts:
    cLMdnsServiceGroupDeviceMacTable.setDescription("This table represents the list of details about the device on a mDNS service group.")
_CLMdnsServiceGroupDeviceMacEntry_Object = MibTableRow
cLMdnsServiceGroupDeviceMacEntry = _CLMdnsServiceGroupDeviceMacEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 8, 1)
)
cLMdnsServiceGroupDeviceMacEntry.setIndexNames(
    (0, "CISCO-LWAPP-MDNS-MIB", "cLMdnsServiceGroupName"),
    (0, "CISCO-LWAPP-MDNS-MIB", "cLMdnsServiceGroupDeviceMac"),
)
if mibBuilder.loadTexts:
    cLMdnsServiceGroupDeviceMacEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLMdnsServiceGroupDeviceMacEntry.setDescription("This object represents the entry about the mDNS service group device details.")
_CLMdnsServiceGroupDeviceMac_Type = MacAddress
_CLMdnsServiceGroupDeviceMac_Object = MibTableColumn
cLMdnsServiceGroupDeviceMac = _CLMdnsServiceGroupDeviceMac_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 8, 1, 1),
    _CLMdnsServiceGroupDeviceMac_Type()
)
cLMdnsServiceGroupDeviceMac.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLMdnsServiceGroupDeviceMac.setStatus("current")
if mibBuilder.loadTexts:
    cLMdnsServiceGroupDeviceMac.setDescription("This object represents the MAC of the device which is grouped in service group.")


class _CLMdnsServiceGroupDeviceName_Type(OctetString):
    """Custom type cLMdnsServiceGroupDeviceName based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 256),
    )


_CLMdnsServiceGroupDeviceName_Type.__name__ = "OctetString"
_CLMdnsServiceGroupDeviceName_Object = MibTableColumn
cLMdnsServiceGroupDeviceName = _CLMdnsServiceGroupDeviceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 8, 1, 2),
    _CLMdnsServiceGroupDeviceName_Type()
)
cLMdnsServiceGroupDeviceName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLMdnsServiceGroupDeviceName.setStatus("current")
if mibBuilder.loadTexts:
    cLMdnsServiceGroupDeviceName.setDescription("This object specifies the unique name of the device in service group.")


class _CLMdnsServiceGroupLocationName_Type(OctetString):
    """Custom type cLMdnsServiceGroupLocationName based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 256),
    )


_CLMdnsServiceGroupLocationName_Type.__name__ = "OctetString"
_CLMdnsServiceGroupLocationName_Object = MibTableColumn
cLMdnsServiceGroupLocationName = _CLMdnsServiceGroupLocationName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 8, 1, 3),
    _CLMdnsServiceGroupLocationName_Type()
)
cLMdnsServiceGroupLocationName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLMdnsServiceGroupLocationName.setStatus("current")
if mibBuilder.loadTexts:
    cLMdnsServiceGroupLocationName.setDescription("This object specifies the location of the device in service group.")


class _CLMdnsServiceGroupLocationType_Type(Integer32):
    """Custom type cLMdnsServiceGroupLocationType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("apName", 1),
          ("apGroup", 2),
          ("apLocation", 3))
    )


_CLMdnsServiceGroupLocationType_Type.__name__ = "Integer32"
_CLMdnsServiceGroupLocationType_Object = MibTableColumn
cLMdnsServiceGroupLocationType = _CLMdnsServiceGroupLocationType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 8, 1, 4),
    _CLMdnsServiceGroupLocationType_Type()
)
cLMdnsServiceGroupLocationType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLMdnsServiceGroupLocationType.setStatus("current")
if mibBuilder.loadTexts:
    cLMdnsServiceGroupLocationType.setDescription("This object specifies the detail about the AP to which the client connects to avail the servies. 1. apName - client connected to this AP, with this apName can access the service. 2. apGroup - client connected to this AP, whose AP group name matches with apGroup can access the service. 3. apLocation - client connected to this AP, whose AP location name matches with apLocation can access the service.")
_CLMdnsServiceGroupDeviceMacRowStatus_Type = RowStatus
_CLMdnsServiceGroupDeviceMacRowStatus_Object = MibTableColumn
cLMdnsServiceGroupDeviceMacRowStatus = _CLMdnsServiceGroupDeviceMacRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 8, 1, 5),
    _CLMdnsServiceGroupDeviceMacRowStatus_Type()
)
cLMdnsServiceGroupDeviceMacRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLMdnsServiceGroupDeviceMacRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLMdnsServiceGroupDeviceMacRowStatus.setDescription("This is the status column for this row and is used to create and delete specific instances of rows in this table.")
_CLMdnsServiceGroupRuleTable_Object = MibTable
cLMdnsServiceGroupRuleTable = _CLMdnsServiceGroupRuleTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 9)
)
if mibBuilder.loadTexts:
    cLMdnsServiceGroupRuleTable.setStatus("current")
if mibBuilder.loadTexts:
    cLMdnsServiceGroupRuleTable.setDescription("This table is about mapping the service group to a rule or set of rules.")
_CLMdnsServiceGroupRuleEntry_Object = MibTableRow
cLMdnsServiceGroupRuleEntry = _CLMdnsServiceGroupRuleEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 9, 1)
)
cLMdnsServiceGroupRuleEntry.setIndexNames(
    (0, "CISCO-LWAPP-MDNS-MIB", "cLMdnsServiceGroupName"),
    (0, "CISCO-LWAPP-MDNS-MIB", "cLMdnsRuleName"),
)
if mibBuilder.loadTexts:
    cLMdnsServiceGroupRuleEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLMdnsServiceGroupRuleEntry.setDescription("An entry in cLMdnsServiceGroupRuleTable contains the rules mapped to the mDNS service group.")


class _CLMdnsRuleName_Type(OctetString):
    """Custom type cLMdnsRuleName based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 266),
    )


_CLMdnsRuleName_Type.__name__ = "OctetString"
_CLMdnsRuleName_Object = MibTableColumn
cLMdnsRuleName = _CLMdnsRuleName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 9, 1, 1),
    _CLMdnsRuleName_Type()
)
cLMdnsRuleName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLMdnsRuleName.setStatus("current")
if mibBuilder.loadTexts:
    cLMdnsRuleName.setDescription("This object represents a mDNS rule name which is added to a rule table.")


class _CLMdnsRuleRole_Type(OctetString):
    """Custom type cLMdnsRuleRole based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 512),
    )


_CLMdnsRuleRole_Type.__name__ = "OctetString"
_CLMdnsRuleRole_Object = MibTableColumn
cLMdnsRuleRole = _CLMdnsRuleRole_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 9, 1, 2),
    _CLMdnsRuleRole_Type()
)
cLMdnsRuleRole.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLMdnsRuleRole.setStatus("current")
if mibBuilder.loadTexts:
    cLMdnsRuleRole.setDescription("This object specifies the set of roles apply to the service group.")


class _CLMdnsRuleUserId_Type(OctetString):
    """Custom type cLMdnsRuleUserId based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 512),
    )


_CLMdnsRuleUserId_Type.__name__ = "OctetString"
_CLMdnsRuleUserId_Object = MibTableColumn
cLMdnsRuleUserId = _CLMdnsRuleUserId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 9, 1, 3),
    _CLMdnsRuleUserId_Type()
)
cLMdnsRuleUserId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLMdnsRuleUserId.setStatus("current")
if mibBuilder.loadTexts:
    cLMdnsRuleUserId.setDescription("This object specifies the set of user id's applied to the service group.")
_CLMdnsServiceGroupRuleRowStatus_Type = RowStatus
_CLMdnsServiceGroupRuleRowStatus_Object = MibTableColumn
cLMdnsServiceGroupRuleRowStatus = _CLMdnsServiceGroupRuleRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 1, 1, 9, 1, 4),
    _CLMdnsServiceGroupRuleRowStatus_Type()
)
cLMdnsServiceGroupRuleRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLMdnsServiceGroupRuleRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLMdnsServiceGroupRuleRowStatus.setDescription("This is the status column for this row and is used to create and delete specific instances of rows in this table.")
_CiscoLwappMdnsMIBConform_ObjectIdentity = ObjectIdentity
ciscoLwappMdnsMIBConform = _CiscoLwappMdnsMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 2)
)
_CiscoLwappMdnsMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoLwappMdnsMIBCompliances = _CiscoLwappMdnsMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 2, 1)
)
_CiscoLwappMdnsMIBGroups_ObjectIdentity = ObjectIdentity
ciscoLwappMdnsMIBGroups = _CiscoLwappMdnsMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 2, 2)
)

# Managed Objects groups

cLMdnsConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 2, 2, 1)
)
cLMdnsConfigGroup.setObjects(
      *(("CISCO-LWAPP-MDNS-MIB", "clMdnsSnoopingEnabled"),
        ("CISCO-LWAPP-MDNS-MIB", "clMdnsQueryInterval"),
        ("CISCO-LWAPP-MDNS-MIB", "clMdnsServiceString"),
        ("CISCO-LWAPP-MDNS-MIB", "clMdnsServiceQueryStatus"),
        ("CISCO-LWAPP-MDNS-MIB", "clMdnsServiceRowStatus"),
        ("CISCO-LWAPP-MDNS-MIB", "clMdnsProfileRowStatus"),
        ("CISCO-LWAPP-MDNS-MIB", "clMdnsProfileServiceRowStatus"))
)
if mibBuilder.loadTexts:
    cLMdnsConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cLMdnsConfigGroup.setDescription("This is a collection of objects which can be used to control mDNS parameters.")

cLMdnsMonitorGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 2, 2, 2)
)
cLMdnsMonitorGroup.setObjects(
      *(("CISCO-LWAPP-MDNS-MIB", "clMdnsProfileWlanCount"),
        ("CISCO-LWAPP-MDNS-MIB", "clMdnsProfileInterfaceCount"),
        ("CISCO-LWAPP-MDNS-MIB", "clMdnsProfileInterfaceGrpCount"),
        ("CISCO-LWAPP-MDNS-MIB", "clMdnsServiceProviderMacAddress"),
        ("CISCO-LWAPP-MDNS-MIB", "clMdnsServiceProviderName"),
        ("CISCO-LWAPP-MDNS-MIB", "clMdnsServiceProviderVlan"),
        ("CISCO-LWAPP-MDNS-MIB", "clMdnsServiceProviderType"),
        ("CISCO-LWAPP-MDNS-MIB", "clMdnsServiceProviderTtl"),
        ("CISCO-LWAPP-MDNS-MIB", "clMdnsServiceProviderTimeLeft"),
        ("CISCO-LWAPP-MDNS-MIB", "clMdnsDomainMacAddress"),
        ("CISCO-LWAPP-MDNS-MIB", "clMdnsDomainIpAddressType"),
        ("CISCO-LWAPP-MDNS-MIB", "clMdnsDomainIpAddress"),
        ("CISCO-LWAPP-MDNS-MIB", "clMdnsDomainVlan"),
        ("CISCO-LWAPP-MDNS-MIB", "clMdnsDomainType"),
        ("CISCO-LWAPP-MDNS-MIB", "clMdnsDomainEntryTtl"),
        ("CISCO-LWAPP-MDNS-MIB", "clMdnsDomainEntryTimeLeft"))
)
if mibBuilder.loadTexts:
    cLMdnsMonitorGroup.setStatus("current")
if mibBuilder.loadTexts:
    cLMdnsMonitorGroup.setDescription("This is a collection of objects which can be used to monitor mDNS parameters.")

cLMdnsServiceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 2, 2, 3)
)
cLMdnsServiceGroup.setObjects(
      *(("CISCO-LWAPP-MDNS-MIB", "cLMdnsServiceGroupDescription"),
        ("CISCO-LWAPP-MDNS-MIB", "cLMdnsServiceGroupRowStatus"),
        ("CISCO-LWAPP-MDNS-MIB", "cLMdnsServiceGroupDeviceName"),
        ("CISCO-LWAPP-MDNS-MIB", "cLMdnsServiceGroupLocationName"),
        ("CISCO-LWAPP-MDNS-MIB", "cLMdnsServiceGroupLocationType"),
        ("CISCO-LWAPP-MDNS-MIB", "cLMdnsServiceGroupDeviceMacRowStatus"),
        ("CISCO-LWAPP-MDNS-MIB", "cLMdnsRuleRole"),
        ("CISCO-LWAPP-MDNS-MIB", "cLMdnsRuleUserId"),
        ("CISCO-LWAPP-MDNS-MIB", "cLMdnsServiceGroupRuleRowStatus"))
)
if mibBuilder.loadTexts:
    cLMdnsServiceGroup.setStatus("current")
if mibBuilder.loadTexts:
    cLMdnsServiceGroup.setDescription("This is a collection of objects which can be used to service mDNS parameters.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoLwappMdnsMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 842, 2, 1, 1)
)
ciscoLwappMdnsMIBCompliance.setObjects(
      *(("CISCO-LWAPP-MDNS-MIB", "cLMdnsConfigGroup"),
        ("CISCO-LWAPP-MDNS-MIB", "cLMdnsMonitorGroup"),
        ("CISCO-LWAPP-MDNS-MIB", "cLMdnsServiceGroup"))
)
if mibBuilder.loadTexts:
    ciscoLwappMdnsMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLwappMdnsMIBCompliance.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappMdnsMIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-LWAPP-MDNS-MIB",
    **{"ciscoLwappMdnsMIB": ciscoLwappMdnsMIB,
       "ciscoLwappMdnsMIBNotifs": ciscoLwappMdnsMIBNotifs,
       "ciscoLwappMdnsMIBObjects": ciscoLwappMdnsMIBObjects,
       "clMdnsConfigObjects": clMdnsConfigObjects,
       "clMdnsGlobalConfig": clMdnsGlobalConfig,
       "clMdnsSnoopingEnabled": clMdnsSnoopingEnabled,
       "clMdnsQueryInterval": clMdnsQueryInterval,
       "clMdnsMasterServiceTable": clMdnsMasterServiceTable,
       "clMdnsMasterServiceEntry": clMdnsMasterServiceEntry,
       "clMdnsServiceName": clMdnsServiceName,
       "clMdnsServiceString": clMdnsServiceString,
       "clMdnsServiceQueryStatus": clMdnsServiceQueryStatus,
       "clMdnsServiceRowStatus": clMdnsServiceRowStatus,
       "clMdnsProfileTable": clMdnsProfileTable,
       "clMdnsProfileEntry": clMdnsProfileEntry,
       "clMdnsProfileName": clMdnsProfileName,
       "clMdnsProfileRowStatus": clMdnsProfileRowStatus,
       "clMdnsProfileWlanCount": clMdnsProfileWlanCount,
       "clMdnsProfileInterfaceCount": clMdnsProfileInterfaceCount,
       "clMdnsProfileInterfaceGrpCount": clMdnsProfileInterfaceGrpCount,
       "clMdnsProfileServiceTable": clMdnsProfileServiceTable,
       "clMdnsProfileServiceEntry": clMdnsProfileServiceEntry,
       "clMdnsProfileServiceRowStatus": clMdnsProfileServiceRowStatus,
       "clMdnsServiceProviderTable": clMdnsServiceProviderTable,
       "clMdnsServiceProviderEntry": clMdnsServiceProviderEntry,
       "clMdnsServiceProviderIndex": clMdnsServiceProviderIndex,
       "clMdnsServiceProviderMacAddress": clMdnsServiceProviderMacAddress,
       "clMdnsServiceProviderName": clMdnsServiceProviderName,
       "clMdnsServiceProviderVlan": clMdnsServiceProviderVlan,
       "clMdnsServiceProviderType": clMdnsServiceProviderType,
       "clMdnsServiceProviderTtl": clMdnsServiceProviderTtl,
       "clMdnsServiceProviderTimeLeft": clMdnsServiceProviderTimeLeft,
       "clMdnsDnipTable": clMdnsDnipTable,
       "clMdnsDnipEntry": clMdnsDnipEntry,
       "clMdnsDomainName": clMdnsDomainName,
       "clMdnsDomainMacAddress": clMdnsDomainMacAddress,
       "clMdnsDomainIpAddressType": clMdnsDomainIpAddressType,
       "clMdnsDomainIpAddress": clMdnsDomainIpAddress,
       "clMdnsDomainVlan": clMdnsDomainVlan,
       "clMdnsDomainType": clMdnsDomainType,
       "clMdnsDomainEntryTtl": clMdnsDomainEntryTtl,
       "clMdnsDomainEntryTimeLeft": clMdnsDomainEntryTimeLeft,
       "cLMdnsServiceGroupTable": cLMdnsServiceGroupTable,
       "cLMdnsServiceGroupEntry": cLMdnsServiceGroupEntry,
       "cLMdnsServiceGroupName": cLMdnsServiceGroupName,
       "cLMdnsServiceGroupDescription": cLMdnsServiceGroupDescription,
       "cLMdnsServiceGroupRowStatus": cLMdnsServiceGroupRowStatus,
       "cLMdnsServiceGroupDeviceMacTable": cLMdnsServiceGroupDeviceMacTable,
       "cLMdnsServiceGroupDeviceMacEntry": cLMdnsServiceGroupDeviceMacEntry,
       "cLMdnsServiceGroupDeviceMac": cLMdnsServiceGroupDeviceMac,
       "cLMdnsServiceGroupDeviceName": cLMdnsServiceGroupDeviceName,
       "cLMdnsServiceGroupLocationName": cLMdnsServiceGroupLocationName,
       "cLMdnsServiceGroupLocationType": cLMdnsServiceGroupLocationType,
       "cLMdnsServiceGroupDeviceMacRowStatus": cLMdnsServiceGroupDeviceMacRowStatus,
       "cLMdnsServiceGroupRuleTable": cLMdnsServiceGroupRuleTable,
       "cLMdnsServiceGroupRuleEntry": cLMdnsServiceGroupRuleEntry,
       "cLMdnsRuleName": cLMdnsRuleName,
       "cLMdnsRuleRole": cLMdnsRuleRole,
       "cLMdnsRuleUserId": cLMdnsRuleUserId,
       "cLMdnsServiceGroupRuleRowStatus": cLMdnsServiceGroupRuleRowStatus,
       "ciscoLwappMdnsMIBConform": ciscoLwappMdnsMIBConform,
       "ciscoLwappMdnsMIBCompliances": ciscoLwappMdnsMIBCompliances,
       "ciscoLwappMdnsMIBCompliance": ciscoLwappMdnsMIBCompliance,
       "ciscoLwappMdnsMIBGroups": ciscoLwappMdnsMIBGroups,
       "cLMdnsConfigGroup": cLMdnsConfigGroup,
       "cLMdnsMonitorGroup": cLMdnsMonitorGroup,
       "cLMdnsServiceGroup": cLMdnsServiceGroup}
)
