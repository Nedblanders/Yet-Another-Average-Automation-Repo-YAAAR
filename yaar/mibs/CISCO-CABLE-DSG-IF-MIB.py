# SNMP MIB module (CISCO-CABLE-DSG-IF-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CABLE-DSG-IF-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:07:47 2026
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

(InterfaceIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex")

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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

ciscoCableDsgIfMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 999)
)
if mibBuilder.loadTexts:
    ciscoCableDsgIfMIB.setRevisions(
        ("2004-03-29 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoCableDsgIfMIB.setLastUpdated("200403290000Z")
if mibBuilder.loadTexts:
    ciscoCableDsgIfMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCableDsgIfMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Dr San Jose, CA 95134 U.S.A. Phone: +1 800 553-NETS E-mail: cs-ubr@cisco.com")
if mibBuilder.loadTexts:
    ciscoCableDsgIfMIB.setDescription("This is the MIB Module for the DOCSIS Set-top Gateway (DSG). The DSG provides a one-way IP datagram transport for Out-Of-Band (OOB) messaging to cable set-top terminals. The one-way IP datagram transport is called a DSG Tunnel. A DSG Tunnel is a multicast IP datagram stream originating at the DOCSIS Set-top Gateway and carrying Out-Of-Band messages intended for set-top terminals. It is carried over one or more downstream DOCSIS channels and is identified by a well know Ethernet unicast MAC address. The well-known Ethernet unicast MAC address is reserved and published by the Conditional Access/Point Of Deployment (CA/POD) provider. A CA/POD provider is limited to eight DSG Tunnels to transport their OOB Messaging. Multiple DSG Tunnels may exist on a single downstream DOCSIS channel. This MIB is implemented as 3 groups, the CA Vendor Table, the DSG Tunnel Table and the Downstream Table. 1) The DSG CA Vendor Table associates a CA Vendor Name with a CA Vendor Index and the current count of tunnels carrying this CA OOB 2) The DSG Tunnel Table associates an input IP Address and an output MAC Address with a CA Vendor Index. 3) The DSG Downstream Table associates a tunnel Index with a DOCSIS downstream channel interface index (ifIndex). These tables are all dynamic in nature. Individual rows can be created or deleted as necessary. In general, the DSG is configured once per CA system.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CcdsgIfCaVendor_ObjectIdentity = ObjectIdentity
ccdsgIfCaVendor = _CcdsgIfCaVendor_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1)
)
_CcdsgIfCaVendorTable_Object = MibTable
ccdsgIfCaVendorTable = _CcdsgIfCaVendorTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 1)
)
if mibBuilder.loadTexts:
    ccdsgIfCaVendorTable.setStatus("current")
if mibBuilder.loadTexts:
    ccdsgIfCaVendorTable.setDescription("The DSG CA Vendor Table associates a CA Vendor Index with the CA Vendor Name and the number of tunnels that carry the CA Vendor's OOB Messaging.")
_CcdsgIfCaVendorEntry_Object = MibTableRow
ccdsgIfCaVendorEntry = _CcdsgIfCaVendorEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 1, 1)
)
ccdsgIfCaVendorEntry.setIndexNames(
    (0, "CISCO-CABLE-DSG-IF-MIB", "ccdsgIfCaVendorIndex"),
)
if mibBuilder.loadTexts:
    ccdsgIfCaVendorEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccdsgIfCaVendorEntry.setDescription("An entry in the CA Vendor Table. Rows are created by an SNMP SET request setting the value of ccdsgifCaVendorRowStatus to 'createAndGo' or 'createAndWait'. Rows are deleted by an SNMP SET request setting the value of ccdsgifCaVendorRowStatus to 'destroy'. Active CA (that are associated to the tunnel) cannot be detroyed till association is removed.")


class _CcdsgIfCaVendorIndex_Type(Unsigned32):
    """Custom type ccdsgIfCaVendorIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CcdsgIfCaVendorIndex_Type.__name__ = "Unsigned32"
_CcdsgIfCaVendorIndex_Object = MibTableColumn
ccdsgIfCaVendorIndex = _CcdsgIfCaVendorIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 1, 1, 1),
    _CcdsgIfCaVendorIndex_Type()
)
ccdsgIfCaVendorIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccdsgIfCaVendorIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccdsgIfCaVendorIndex.setDescription("The row index into the CA Vendor Table")


class _CcdsgIfCaVendorName_Type(SnmpAdminString):
    """Custom type ccdsgIfCaVendorName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 20),
    )


_CcdsgIfCaVendorName_Type.__name__ = "SnmpAdminString"
_CcdsgIfCaVendorName_Object = MibTableColumn
ccdsgIfCaVendorName = _CcdsgIfCaVendorName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 1, 1, 2),
    _CcdsgIfCaVendorName_Type()
)
ccdsgIfCaVendorName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccdsgIfCaVendorName.setStatus("current")
if mibBuilder.loadTexts:
    ccdsgIfCaVendorName.setDescription("The name of the CA Vendor.")


class _CcdsgIfCaVendorTunnelCnt_Type(Integer32):
    """Custom type ccdsgIfCaVendorTunnelCnt based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 8),
    )


_CcdsgIfCaVendorTunnelCnt_Type.__name__ = "Integer32"
_CcdsgIfCaVendorTunnelCnt_Object = MibTableColumn
ccdsgIfCaVendorTunnelCnt = _CcdsgIfCaVendorTunnelCnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 1, 1, 3),
    _CcdsgIfCaVendorTunnelCnt_Type()
)
ccdsgIfCaVendorTunnelCnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccdsgIfCaVendorTunnelCnt.setStatus("current")
if mibBuilder.loadTexts:
    ccdsgIfCaVendorTunnelCnt.setDescription("The total count of Tunnel(s) configured for the CA vendor. The value 0 implies that no tunnel is currently configured for this CA vendor.")
_CcdsgIfCaVendorRowStatus_Type = RowStatus
_CcdsgIfCaVendorRowStatus_Object = MibTableColumn
ccdsgIfCaVendorRowStatus = _CcdsgIfCaVendorRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 1, 1, 4),
    _CcdsgIfCaVendorRowStatus_Type()
)
ccdsgIfCaVendorRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccdsgIfCaVendorRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccdsgIfCaVendorRowStatus.setDescription("The status of the row. A value of active(1) indicates that DSG forwards OOB messages onto the DSG Tunnel.")
_CcdsgIfTunnel_ObjectIdentity = ObjectIdentity
ccdsgIfTunnel = _CcdsgIfTunnel_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2)
)
_CcdsgIfTunnelTable_Object = MibTable
ccdsgIfTunnelTable = _CcdsgIfTunnelTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2, 1)
)
if mibBuilder.loadTexts:
    ccdsgIfTunnelTable.setStatus("current")
if mibBuilder.loadTexts:
    ccdsgIfTunnelTable.setDescription("The DSG Tunnel Table associates an input IP Address and an output MAC Address with a CA Vendor Index.")
_CcdsgIfTunnelEntry_Object = MibTableRow
ccdsgIfTunnelEntry = _CcdsgIfTunnelEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2, 1, 1)
)
ccdsgIfTunnelEntry.setIndexNames(
    (0, "CISCO-CABLE-DSG-IF-MIB", "ccdsgIfTunnelIndex"),
)
if mibBuilder.loadTexts:
    ccdsgIfTunnelEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccdsgIfTunnelEntry.setDescription("An entry in the DSG Tunnel Table. Rows are created by an SNMP SET request setting the value of ccdsgIfTunnelRowStatus to 'createAndGo' or 'createAndWait'. Rows are deleted by an SNMP SET request setting the value of ccdsgIfTunnelRowStatus to 'destroy'.")


class _CcdsgIfTunnelIndex_Type(Unsigned32):
    """Custom type ccdsgIfTunnelIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CcdsgIfTunnelIndex_Type.__name__ = "Unsigned32"
_CcdsgIfTunnelIndex_Object = MibTableColumn
ccdsgIfTunnelIndex = _CcdsgIfTunnelIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2, 1, 1, 1),
    _CcdsgIfTunnelIndex_Type()
)
ccdsgIfTunnelIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccdsgIfTunnelIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccdsgIfTunnelIndex.setDescription("The row index into the DSG Tunnel table.")
_CcdsgIfTunnelInAddressType_Type = InetAddressType
_CcdsgIfTunnelInAddressType_Object = MibTableColumn
ccdsgIfTunnelInAddressType = _CcdsgIfTunnelInAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2, 1, 1, 2),
    _CcdsgIfTunnelInAddressType_Type()
)
ccdsgIfTunnelInAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccdsgIfTunnelInAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ccdsgIfTunnelInAddressType.setDescription("The type of internet address of ccdsgIfTunnelInIpAddress. Cannot be changed if the value of ccdsgIfTunnelRowStatus is active.")
_CcdsgIfTunnelInIpAddress_Type = InetAddress
_CcdsgIfTunnelInIpAddress_Object = MibTableColumn
ccdsgIfTunnelInIpAddress = _CcdsgIfTunnelInIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2, 1, 1, 3),
    _CcdsgIfTunnelInIpAddress_Type()
)
ccdsgIfTunnelInIpAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccdsgIfTunnelInIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccdsgIfTunnelInIpAddress.setDescription("The DSG Tunnel Input IP address. Cannot be changed if the value of ccdsgIfTunnelRowStatus is active.")
_CcdsgIfTunnelMacAddress_Type = MacAddress
_CcdsgIfTunnelMacAddress_Object = MibTableColumn
ccdsgIfTunnelMacAddress = _CcdsgIfTunnelMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2, 1, 1, 4),
    _CcdsgIfTunnelMacAddress_Type()
)
ccdsgIfTunnelMacAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccdsgIfTunnelMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccdsgIfTunnelMacAddress.setDescription("The the DSG Tunnel Output MAC address. Cannot be changed if the value of ccdsgTunnelRowStatus is active.")


class _CcdsgIfTunnelCaVendorIndex_Type(Unsigned32):
    """Custom type ccdsgIfTunnelCaVendorIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CcdsgIfTunnelCaVendorIndex_Type.__name__ = "Unsigned32"
_CcdsgIfTunnelCaVendorIndex_Object = MibTableColumn
ccdsgIfTunnelCaVendorIndex = _CcdsgIfTunnelCaVendorIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2, 1, 1, 5),
    _CcdsgIfTunnelCaVendorIndex_Type()
)
ccdsgIfTunnelCaVendorIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccdsgIfTunnelCaVendorIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccdsgIfTunnelCaVendorIndex.setDescription("The index in ccdsgIfCaVendorTable describing the vendor information associated with this particular tunnel. If no associated entry in ccdsgIfCaVendorTable exists, this object should be zero.")
_CcdsgIfTunnelRowStatus_Type = RowStatus
_CcdsgIfTunnelRowStatus_Object = MibTableColumn
ccdsgIfTunnelRowStatus = _CcdsgIfTunnelRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2, 1, 1, 6),
    _CcdsgIfTunnelRowStatus_Type()
)
ccdsgIfTunnelRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccdsgIfTunnelRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccdsgIfTunnelRowStatus.setDescription("The status of the row.")
_CcdsgIfDownstream_ObjectIdentity = ObjectIdentity
ccdsgIfDownstream = _CcdsgIfDownstream_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 3)
)
_CcdsgIfDownstreamTable_Object = MibTable
ccdsgIfDownstreamTable = _CcdsgIfDownstreamTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 3, 1)
)
if mibBuilder.loadTexts:
    ccdsgIfDownstreamTable.setStatus("current")
if mibBuilder.loadTexts:
    ccdsgIfDownstreamTable.setDescription("The DSG Downstream Table associates a Tunnel Index with a DOCSIS downstream channel interface index (ifIndex). It could have a same tunnel associated to multiple downstream channel and vise versa.")
_CcdsgIfDownstreamEntry_Object = MibTableRow
ccdsgIfDownstreamEntry = _CcdsgIfDownstreamEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 3, 1, 1)
)
ccdsgIfDownstreamEntry.setIndexNames(
    (0, "CISCO-CABLE-DSG-IF-MIB", "ccdsgIfDownDsgIndex"),
)
if mibBuilder.loadTexts:
    ccdsgIfDownstreamEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccdsgIfDownstreamEntry.setDescription("An entry in the DSG Downstream Table. Rows are created by an SNMP SET request setting the value of ccdsgIfDownRowStatus to 'createAndGo' or 'createAndWait'. Rows are deleted by an SNMP SET request setting the value of ccdsgIfDownRowStatus to 'destroy'.")


class _CcdsgIfDownDsgIndex_Type(Unsigned32):
    """Custom type ccdsgIfDownDsgIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CcdsgIfDownDsgIndex_Type.__name__ = "Unsigned32"
_CcdsgIfDownDsgIndex_Object = MibTableColumn
ccdsgIfDownDsgIndex = _CcdsgIfDownDsgIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 3, 1, 1, 1),
    _CcdsgIfDownDsgIndex_Type()
)
ccdsgIfDownDsgIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccdsgIfDownDsgIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccdsgIfDownDsgIndex.setDescription("The row index into the the downstream DSG table.")


class _CcdsgIfDownTunnelIndex_Type(Unsigned32):
    """Custom type ccdsgIfDownTunnelIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CcdsgIfDownTunnelIndex_Type.__name__ = "Unsigned32"
_CcdsgIfDownTunnelIndex_Object = MibTableColumn
ccdsgIfDownTunnelIndex = _CcdsgIfDownTunnelIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 3, 1, 1, 2),
    _CcdsgIfDownTunnelIndex_Type()
)
ccdsgIfDownTunnelIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccdsgIfDownTunnelIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccdsgIfDownTunnelIndex.setDescription("The index in ccdsgIfTunnelTable (ccdsgIfTunnelIndex) describing the Tunnel information associated with particular downstream(s).")
_CcdsgIfDownIfIndex_Type = InterfaceIndex
_CcdsgIfDownIfIndex_Object = MibTableColumn
ccdsgIfDownIfIndex = _CcdsgIfDownIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 3, 1, 1, 3),
    _CcdsgIfDownIfIndex_Type()
)
ccdsgIfDownIfIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccdsgIfDownIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccdsgIfDownIfIndex.setDescription("The interface index (ifIndex) of this downstream.")
_CcdsgIfDownRowStatus_Type = RowStatus
_CcdsgIfDownRowStatus_Object = MibTableColumn
ccdsgIfDownRowStatus = _CcdsgIfDownRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 3, 1, 1, 4),
    _CcdsgIfDownRowStatus_Type()
)
ccdsgIfDownRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccdsgIfDownRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccdsgIfDownRowStatus.setDescription("The status of the row.")
_CiscoCableDsgIfConformance_ObjectIdentity = ObjectIdentity
ciscoCableDsgIfConformance = _CiscoCableDsgIfConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 4)
)
_CiscoCableDsgIfCompliances_ObjectIdentity = ObjectIdentity
ciscoCableDsgIfCompliances = _CiscoCableDsgIfCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 4, 1)
)
_CiscoCableDsgIfGroups_ObjectIdentity = ObjectIdentity
ciscoCableDsgIfGroups = _CiscoCableDsgIfGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 4, 2)
)

# Managed Objects groups

ccdsgIfCaVendorGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 4, 2, 1)
)
ccdsgIfCaVendorGroup.setObjects(
      *(("CISCO-CABLE-DSG-IF-MIB", "ccdsgIfCaVendorName"),
        ("CISCO-CABLE-DSG-IF-MIB", "ccdsgIfCaVendorTunnelCnt"),
        ("CISCO-CABLE-DSG-IF-MIB", "ccdsgIfCaVendorRowStatus"))
)
if mibBuilder.loadTexts:
    ccdsgIfCaVendorGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccdsgIfCaVendorGroup.setDescription("A collection of objects providing CA Vendor configuration.")

ccdsgIfTunnelGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 4, 2, 2)
)
ccdsgIfTunnelGroup.setObjects(
      *(("CISCO-CABLE-DSG-IF-MIB", "ccdsgIfTunnelInAddressType"),
        ("CISCO-CABLE-DSG-IF-MIB", "ccdsgIfTunnelInIpAddress"),
        ("CISCO-CABLE-DSG-IF-MIB", "ccdsgIfTunnelMacAddress"),
        ("CISCO-CABLE-DSG-IF-MIB", "ccdsgIfTunnelCaVendorIndex"),
        ("CISCO-CABLE-DSG-IF-MIB", "ccdsgIfTunnelRowStatus"))
)
if mibBuilder.loadTexts:
    ccdsgIfTunnelGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccdsgIfTunnelGroup.setDescription("A collection of objects providing DSG Tunnel configuration.")

ccdsgIfDownstreamGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 4, 2, 3)
)
ccdsgIfDownstreamGroup.setObjects(
      *(("CISCO-CABLE-DSG-IF-MIB", "ccdsgIfDownTunnelIndex"),
        ("CISCO-CABLE-DSG-IF-MIB", "ccdsgIfDownIfIndex"),
        ("CISCO-CABLE-DSG-IF-MIB", "ccdsgIfDownRowStatus"))
)
if mibBuilder.loadTexts:
    ccdsgIfDownstreamGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccdsgIfDownstreamGroup.setDescription("A collection of objects providing DSG Downstream configuration.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ccdsgIfBasicCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 4, 1, 1)
)
ccdsgIfBasicCompliance.setObjects(
      *(("CISCO-CABLE-DSG-IF-MIB", "ccdsgIfCaVendorGroup"),
        ("CISCO-CABLE-DSG-IF-MIB", "ccdsgIfTunnelGroup"),
        ("CISCO-CABLE-DSG-IF-MIB", "ccdsgIfDownstreamGroup"))
)
if mibBuilder.loadTexts:
    ccdsgIfBasicCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccdsgIfBasicCompliance.setDescription("The compliance statement for DOCSIS Set-top Gateway systems.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CABLE-DSG-IF-MIB",
    **{"ciscoCableDsgIfMIB": ciscoCableDsgIfMIB,
       "ccdsgIfCaVendor": ccdsgIfCaVendor,
       "ccdsgIfCaVendorTable": ccdsgIfCaVendorTable,
       "ccdsgIfCaVendorEntry": ccdsgIfCaVendorEntry,
       "ccdsgIfCaVendorIndex": ccdsgIfCaVendorIndex,
       "ccdsgIfCaVendorName": ccdsgIfCaVendorName,
       "ccdsgIfCaVendorTunnelCnt": ccdsgIfCaVendorTunnelCnt,
       "ccdsgIfCaVendorRowStatus": ccdsgIfCaVendorRowStatus,
       "ccdsgIfTunnel": ccdsgIfTunnel,
       "ccdsgIfTunnelTable": ccdsgIfTunnelTable,
       "ccdsgIfTunnelEntry": ccdsgIfTunnelEntry,
       "ccdsgIfTunnelIndex": ccdsgIfTunnelIndex,
       "ccdsgIfTunnelInAddressType": ccdsgIfTunnelInAddressType,
       "ccdsgIfTunnelInIpAddress": ccdsgIfTunnelInIpAddress,
       "ccdsgIfTunnelMacAddress": ccdsgIfTunnelMacAddress,
       "ccdsgIfTunnelCaVendorIndex": ccdsgIfTunnelCaVendorIndex,
       "ccdsgIfTunnelRowStatus": ccdsgIfTunnelRowStatus,
       "ccdsgIfDownstream": ccdsgIfDownstream,
       "ccdsgIfDownstreamTable": ccdsgIfDownstreamTable,
       "ccdsgIfDownstreamEntry": ccdsgIfDownstreamEntry,
       "ccdsgIfDownDsgIndex": ccdsgIfDownDsgIndex,
       "ccdsgIfDownTunnelIndex": ccdsgIfDownTunnelIndex,
       "ccdsgIfDownIfIndex": ccdsgIfDownIfIndex,
       "ccdsgIfDownRowStatus": ccdsgIfDownRowStatus,
       "ciscoCableDsgIfConformance": ciscoCableDsgIfConformance,
       "ciscoCableDsgIfCompliances": ciscoCableDsgIfCompliances,
       "ccdsgIfBasicCompliance": ccdsgIfBasicCompliance,
       "ciscoCableDsgIfGroups": ciscoCableDsgIfGroups,
       "ccdsgIfCaVendorGroup": ccdsgIfCaVendorGroup,
       "ccdsgIfTunnelGroup": ccdsgIfTunnelGroup,
       "ccdsgIfDownstreamGroup": ccdsgIfDownstreamGroup}
)
