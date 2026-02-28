# SNMP MIB module (TUNNEL-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\TUNNEL-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:39:55 2026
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

(IANAtunnelType,) = mibBuilder.importSymbols(
    "IANAifType-MIB",
    "IANAtunnelType")

(InterfaceIndexOrZero,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero",
    "ifIndex")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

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
 iso,
 transmission) = mibBuilder.importSymbols(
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
    "iso",
    "transmission")

(DisplayString,
 PhysAddress,
 RowStatus,
 StorageType,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention")


# MODULE-IDENTITY

tunnelMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 10, 131)
)
if mibBuilder.loadTexts:
    tunnelMIB.setRevisions(
        ("2005-05-16 00:00",
         "1999-08-24 12:00")
    )
if mibBuilder.loadTexts:
    tunnelMIB.setLastUpdated("200505160000Z")
if mibBuilder.loadTexts:
    tunnelMIB.setOrganization("IETF IP Version 6 (IPv6) Working Group")
if mibBuilder.loadTexts:
    tunnelMIB.setContactInfo(" Dave Thaler Microsoft Corporation One Microsoft Way Redmond, WA 98052-6399 EMail: dthaler@microsoft.com")
if mibBuilder.loadTexts:
    tunnelMIB.setDescription("The MIB module for management of IP Tunnels, independent of the specific encapsulation scheme in use. Copyright (C) The Internet Society (2005). This version of this MIB module is part of RFC 4087; see the RFC itself for full legal notices.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_TunnelMIBObjects_ObjectIdentity = ObjectIdentity
tunnelMIBObjects = _TunnelMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 131, 1)
)
_Tunnel_ObjectIdentity = ObjectIdentity
tunnel = _Tunnel_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 131, 1, 1)
)
_TunnelIfTable_Object = MibTable
tunnelIfTable = _TunnelIfTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 131, 1, 1, 1)
)
if mibBuilder.loadTexts:
    tunnelIfTable.setStatus("current")
if mibBuilder.loadTexts:
    tunnelIfTable.setDescription("The (conceptual) table containing information on configured tunnels.")
_TunnelIfEntry_Object = MibTableRow
tunnelIfEntry = _TunnelIfEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 131, 1, 1, 1, 1)
)
tunnelIfEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    tunnelIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    tunnelIfEntry.setDescription("An entry (conceptual row) containing the information on a particular configured tunnel.")
_TunnelIfLocalAddress_Type = IpAddress
_TunnelIfLocalAddress_Object = MibTableColumn
tunnelIfLocalAddress = _TunnelIfLocalAddress_Object(
    (1, 3, 6, 1, 2, 1, 10, 131, 1, 1, 1, 1, 1),
    _TunnelIfLocalAddress_Type()
)
tunnelIfLocalAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tunnelIfLocalAddress.setStatus("deprecated")
if mibBuilder.loadTexts:
    tunnelIfLocalAddress.setDescription("The address of the local endpoint of the tunnel (i.e., the source address used in the outer IP header), or 0.0.0.0 if unknown or if the tunnel is over IPv6. Since this object does not support IPv6, it is deprecated in favor of tunnelIfLocalInetAddress.")
_TunnelIfRemoteAddress_Type = IpAddress
_TunnelIfRemoteAddress_Object = MibTableColumn
tunnelIfRemoteAddress = _TunnelIfRemoteAddress_Object(
    (1, 3, 6, 1, 2, 1, 10, 131, 1, 1, 1, 1, 2),
    _TunnelIfRemoteAddress_Type()
)
tunnelIfRemoteAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tunnelIfRemoteAddress.setStatus("deprecated")
if mibBuilder.loadTexts:
    tunnelIfRemoteAddress.setDescription("The address of the remote endpoint of the tunnel (i.e., the destination address used in the outer IP header), or 0.0.0.0 if unknown, or an IPv6 address, or the tunnel is not a point-to-point link (e.g., if it is a 6to4 tunnel). Since this object does not support IPv6, it is deprecated in favor of tunnelIfRemoteInetAddress.")
_TunnelIfEncapsMethod_Type = IANAtunnelType
_TunnelIfEncapsMethod_Object = MibTableColumn
tunnelIfEncapsMethod = _TunnelIfEncapsMethod_Object(
    (1, 3, 6, 1, 2, 1, 10, 131, 1, 1, 1, 1, 3),
    _TunnelIfEncapsMethod_Type()
)
tunnelIfEncapsMethod.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tunnelIfEncapsMethod.setStatus("current")
if mibBuilder.loadTexts:
    tunnelIfEncapsMethod.setDescription("The encapsulation method used by the tunnel.")


class _TunnelIfHopLimit_Type(Integer32):
    """Custom type tunnelIfHopLimit based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 255),
    )


_TunnelIfHopLimit_Type.__name__ = "Integer32"
_TunnelIfHopLimit_Object = MibTableColumn
tunnelIfHopLimit = _TunnelIfHopLimit_Object(
    (1, 3, 6, 1, 2, 1, 10, 131, 1, 1, 1, 1, 4),
    _TunnelIfHopLimit_Type()
)
tunnelIfHopLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    tunnelIfHopLimit.setStatus("current")
if mibBuilder.loadTexts:
    tunnelIfHopLimit.setDescription("The IPv4 TTL or IPv6 Hop Limit to use in the outer IP header. A value of 0 indicates that the value is copied from the payload's header.")


class _TunnelIfSecurity_Type(Integer32):
    """Custom type tunnelIfSecurity based on Integer32"""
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
          ("ipsec", 2),
          ("other", 3))
    )


_TunnelIfSecurity_Type.__name__ = "Integer32"
_TunnelIfSecurity_Object = MibTableColumn
tunnelIfSecurity = _TunnelIfSecurity_Object(
    (1, 3, 6, 1, 2, 1, 10, 131, 1, 1, 1, 1, 5),
    _TunnelIfSecurity_Type()
)
tunnelIfSecurity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tunnelIfSecurity.setStatus("current")
if mibBuilder.loadTexts:
    tunnelIfSecurity.setDescription("The method used by the tunnel to secure the outer IP header. The value ipsec indicates that IPsec is used between the tunnel endpoints for authentication or encryption or both. More specific security-related information may be available in a MIB module for the security protocol in use.")


class _TunnelIfTOS_Type(Integer32):
    """Custom type tunnelIfTOS based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-2, 63),
    )


_TunnelIfTOS_Type.__name__ = "Integer32"
_TunnelIfTOS_Object = MibTableColumn
tunnelIfTOS = _TunnelIfTOS_Object(
    (1, 3, 6, 1, 2, 1, 10, 131, 1, 1, 1, 1, 6),
    _TunnelIfTOS_Type()
)
tunnelIfTOS.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    tunnelIfTOS.setStatus("current")
if mibBuilder.loadTexts:
    tunnelIfTOS.setDescription("The method used to set the high 6 bits (the differentiated services codepoint) of the IPv4 TOS or IPv6 Traffic Class in the outer IP header. A value of -1 indicates that the bits are copied from the payload's header. A value of -2 indicates that a traffic conditioner is invoked and more information may be available in a traffic conditioner MIB module. A value between 0 and 63 inclusive indicates that the bit field is set to the indicated value. Note: instead of the name tunnelIfTOS, a better name would have been tunnelIfDSCPMethod, but the existing name appeared in RFC 2667 and existing objects cannot be renamed.")


class _TunnelIfFlowLabel_Type(Integer32):
    """Custom type tunnelIfFlowLabel based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 100),
    )


_TunnelIfFlowLabel_Type.__name__ = "Integer32"
_TunnelIfFlowLabel_Object = MibTableColumn
tunnelIfFlowLabel = _TunnelIfFlowLabel_Object(
    (1, 3, 6, 1, 2, 1, 10, 131, 1, 1, 1, 1, 7),
    _TunnelIfFlowLabel_Type()
)
tunnelIfFlowLabel.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    tunnelIfFlowLabel.setStatus("current")
if mibBuilder.loadTexts:
    tunnelIfFlowLabel.setDescription("The method used to set the IPv6 Flow Label value. This object need not be present in rows where tunnelIfAddressType indicates the tunnel is not over IPv6. A value of -1 indicates that a traffic conditioner is invoked and more information may be available in a traffic conditioner MIB. Any other value indicates that the Flow Label field is set to the indicated value.")
_TunnelIfAddressType_Type = InetAddressType
_TunnelIfAddressType_Object = MibTableColumn
tunnelIfAddressType = _TunnelIfAddressType_Object(
    (1, 3, 6, 1, 2, 1, 10, 131, 1, 1, 1, 1, 8),
    _TunnelIfAddressType_Type()
)
tunnelIfAddressType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    tunnelIfAddressType.setStatus("current")
if mibBuilder.loadTexts:
    tunnelIfAddressType.setDescription("The type of address in the corresponding tunnelIfLocalInetAddress and tunnelIfRemoteInetAddress objects.")
_TunnelIfLocalInetAddress_Type = InetAddress
_TunnelIfLocalInetAddress_Object = MibTableColumn
tunnelIfLocalInetAddress = _TunnelIfLocalInetAddress_Object(
    (1, 3, 6, 1, 2, 1, 10, 131, 1, 1, 1, 1, 9),
    _TunnelIfLocalInetAddress_Type()
)
tunnelIfLocalInetAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    tunnelIfLocalInetAddress.setStatus("current")
if mibBuilder.loadTexts:
    tunnelIfLocalInetAddress.setDescription("The address of the local endpoint of the tunnel (i.e., the source address used in the outer IP header). If the address is unknown, the value is 0.0.0.0 for IPv4 or :: for IPv6. The type of this object is given by tunnelIfAddressType.")
_TunnelIfRemoteInetAddress_Type = InetAddress
_TunnelIfRemoteInetAddress_Object = MibTableColumn
tunnelIfRemoteInetAddress = _TunnelIfRemoteInetAddress_Object(
    (1, 3, 6, 1, 2, 1, 10, 131, 1, 1, 1, 1, 10),
    _TunnelIfRemoteInetAddress_Type()
)
tunnelIfRemoteInetAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    tunnelIfRemoteInetAddress.setStatus("current")
if mibBuilder.loadTexts:
    tunnelIfRemoteInetAddress.setDescription("The address of the remote endpoint of the tunnel (i.e., the destination address used in the outer IP header). If the address is unknown or the tunnel is not a point-to-point link (e.g., if it is a 6to4 tunnel), the value is 0.0.0.0 for tunnels over IPv4 or :: for tunnels over IPv6. The type of this object is given by tunnelIfAddressType.")


class _TunnelIfEncapsLimit_Type(Integer32):
    """Custom type tunnelIfEncapsLimit based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, -1),
        ValueRangeConstraint(0, 255),
    )


_TunnelIfEncapsLimit_Type.__name__ = "Integer32"
_TunnelIfEncapsLimit_Object = MibTableColumn
tunnelIfEncapsLimit = _TunnelIfEncapsLimit_Object(
    (1, 3, 6, 1, 2, 1, 10, 131, 1, 1, 1, 1, 11),
    _TunnelIfEncapsLimit_Type()
)
tunnelIfEncapsLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    tunnelIfEncapsLimit.setStatus("current")
if mibBuilder.loadTexts:
    tunnelIfEncapsLimit.setReference("RFC 2473, section 4.1.1")
if mibBuilder.loadTexts:
    tunnelIfEncapsLimit.setDescription("The maximum number of additional encapsulations permitted for packets undergoing encapsulation at this node. A value of -1 indicates that no limit is present (except as a result of the packet size).")
_TunnelConfigTable_Object = MibTable
tunnelConfigTable = _TunnelConfigTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 131, 1, 1, 2)
)
if mibBuilder.loadTexts:
    tunnelConfigTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    tunnelConfigTable.setDescription("The (conceptual) table containing information on configured tunnels. This table can be used to map a set of tunnel endpoints to the associated ifIndex value. It can also be used for row creation. Note that every row in the tunnelIfTable with a fixed IPv4 destination address should have a corresponding row in the tunnelConfigTable, regardless of whether it was created via SNMP. Since this table does not support IPv6, it is deprecated in favor of tunnelInetConfigTable.")
_TunnelConfigEntry_Object = MibTableRow
tunnelConfigEntry = _TunnelConfigEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 131, 1, 1, 2, 1)
)
tunnelConfigEntry.setIndexNames(
    (0, "TUNNEL-MIB", "tunnelConfigLocalAddress"),
    (0, "TUNNEL-MIB", "tunnelConfigRemoteAddress"),
    (0, "TUNNEL-MIB", "tunnelConfigEncapsMethod"),
    (0, "TUNNEL-MIB", "tunnelConfigID"),
)
if mibBuilder.loadTexts:
    tunnelConfigEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    tunnelConfigEntry.setDescription("An entry (conceptual row) containing the information on a particular configured tunnel. Since this entry does not support IPv6, it is deprecated in favor of tunnelInetConfigEntry.")
_TunnelConfigLocalAddress_Type = IpAddress
_TunnelConfigLocalAddress_Object = MibTableColumn
tunnelConfigLocalAddress = _TunnelConfigLocalAddress_Object(
    (1, 3, 6, 1, 2, 1, 10, 131, 1, 1, 2, 1, 1),
    _TunnelConfigLocalAddress_Type()
)
tunnelConfigLocalAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    tunnelConfigLocalAddress.setStatus("deprecated")
if mibBuilder.loadTexts:
    tunnelConfigLocalAddress.setDescription("The address of the local endpoint of the tunnel, or 0.0.0.0 if the device is free to choose any of its addresses at tunnel establishment time. Since this object does not support IPv6, it is deprecated in favor of tunnelInetConfigLocalAddress.")
_TunnelConfigRemoteAddress_Type = IpAddress
_TunnelConfigRemoteAddress_Object = MibTableColumn
tunnelConfigRemoteAddress = _TunnelConfigRemoteAddress_Object(
    (1, 3, 6, 1, 2, 1, 10, 131, 1, 1, 2, 1, 2),
    _TunnelConfigRemoteAddress_Type()
)
tunnelConfigRemoteAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    tunnelConfigRemoteAddress.setStatus("deprecated")
if mibBuilder.loadTexts:
    tunnelConfigRemoteAddress.setDescription("The address of the remote endpoint of the tunnel. Since this object does not support IPv6, it is deprecated in favor of tunnelInetConfigRemoteAddress.")
_TunnelConfigEncapsMethod_Type = IANAtunnelType
_TunnelConfigEncapsMethod_Object = MibTableColumn
tunnelConfigEncapsMethod = _TunnelConfigEncapsMethod_Object(
    (1, 3, 6, 1, 2, 1, 10, 131, 1, 1, 2, 1, 3),
    _TunnelConfigEncapsMethod_Type()
)
tunnelConfigEncapsMethod.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    tunnelConfigEncapsMethod.setStatus("deprecated")
if mibBuilder.loadTexts:
    tunnelConfigEncapsMethod.setDescription("The encapsulation method used by the tunnel. Since this object does not support IPv6, it is deprecated in favor of tunnelInetConfigEncapsMethod.")


class _TunnelConfigID_Type(Integer32):
    """Custom type tunnelConfigID based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_TunnelConfigID_Type.__name__ = "Integer32"
_TunnelConfigID_Object = MibTableColumn
tunnelConfigID = _TunnelConfigID_Object(
    (1, 3, 6, 1, 2, 1, 10, 131, 1, 1, 2, 1, 4),
    _TunnelConfigID_Type()
)
tunnelConfigID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    tunnelConfigID.setStatus("deprecated")
if mibBuilder.loadTexts:
    tunnelConfigID.setDescription("An identifier used to distinguish between multiple tunnels of the same encapsulation method, with the same endpoints. If the encapsulation protocol only allows one tunnel per set of endpoint addresses (such as for GRE or IP-in-IP), the value of this object is 1. For encapsulation methods (such as L2F) which allow multiple parallel tunnels, the manager is responsible for choosing any ID which does not conflict with an existing row, such as choosing a random number. Since this object does not support IPv6, it is deprecated in favor of tunnelInetConfigID.")
_TunnelConfigIfIndex_Type = InterfaceIndexOrZero
_TunnelConfigIfIndex_Object = MibTableColumn
tunnelConfigIfIndex = _TunnelConfigIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 131, 1, 1, 2, 1, 5),
    _TunnelConfigIfIndex_Type()
)
tunnelConfigIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tunnelConfigIfIndex.setStatus("deprecated")
if mibBuilder.loadTexts:
    tunnelConfigIfIndex.setDescription("If the value of tunnelConfigStatus for this row is active, then this object contains the value of ifIndex corresponding to the tunnel interface. A value of 0 is not legal in the active state, and means that the interface index has not yet been assigned. Since this object does not support IPv6, it is deprecated in favor of tunnelInetConfigIfIndex.")
_TunnelConfigStatus_Type = RowStatus
_TunnelConfigStatus_Object = MibTableColumn
tunnelConfigStatus = _TunnelConfigStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 131, 1, 1, 2, 1, 6),
    _TunnelConfigStatus_Type()
)
tunnelConfigStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    tunnelConfigStatus.setStatus("deprecated")
if mibBuilder.loadTexts:
    tunnelConfigStatus.setDescription("The status of this row, by which new entries may be created, or old entries deleted from this table. The agent need not support setting this object to createAndWait or notInService since there are no other writable objects in this table, and writable objects in rows of corresponding tables such as the tunnelIfTable may be modified while this row is active. To create a row in this table for an encapsulation method which does not support multiple parallel tunnels with the same endpoints, the management station should simply use a tunnelConfigID of 1, and set tunnelConfigStatus to createAndGo. For encapsulation methods such as L2F which allow multiple parallel tunnels, the management station may select a pseudo-random number to use as the tunnelConfigID and set tunnelConfigStatus to createAndGo. In the event that this ID is already in use and an inconsistentValue is returned in response to the set operation, the management station should simply select a new pseudo-random number and retry the operation. Creating a row in this table will cause an interface index to be assigned by the agent in an implementation-dependent manner, and corresponding rows will be instantiated in the ifTable and the tunnelIfTable. The status of this row will become active as soon as the agent assigns the interface index, regardless of whether the interface is operationally up. Deleting a row in this table will likewise delete the corresponding row in the ifTable and in the tunnelIfTable. Since this object does not support IPv6, it is deprecated in favor of tunnelInetConfigStatus.")
_TunnelInetConfigTable_Object = MibTable
tunnelInetConfigTable = _TunnelInetConfigTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 131, 1, 1, 3)
)
if mibBuilder.loadTexts:
    tunnelInetConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    tunnelInetConfigTable.setDescription("The (conceptual) table containing information on configured tunnels. This table can be used to map a set of tunnel endpoints to the associated ifIndex value. It can also be used for row creation. Note that every row in the tunnelIfTable with a fixed destination address should have a corresponding row in the tunnelInetConfigTable, regardless of whether it was created via SNMP.")
_TunnelInetConfigEntry_Object = MibTableRow
tunnelInetConfigEntry = _TunnelInetConfigEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 131, 1, 1, 3, 1)
)
tunnelInetConfigEntry.setIndexNames(
    (0, "TUNNEL-MIB", "tunnelInetConfigAddressType"),
    (0, "TUNNEL-MIB", "tunnelInetConfigLocalAddress"),
    (0, "TUNNEL-MIB", "tunnelInetConfigRemoteAddress"),
    (0, "TUNNEL-MIB", "tunnelInetConfigEncapsMethod"),
    (0, "TUNNEL-MIB", "tunnelInetConfigID"),
)
if mibBuilder.loadTexts:
    tunnelInetConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    tunnelInetConfigEntry.setDescription("An entry (conceptual row) containing the information on a particular configured tunnel. Note that there is a 128 subid maximum for object OIDs. Implementers need to be aware that if the total number of octets in tunnelInetConfigLocalAddress and tunnelInetConfigRemoteAddress exceeds 110 then OIDs of column instances in this table will have more than 128 sub-identifiers and cannot be accessed using SNMPv1, SNMPv2c, or SNMPv3. In practice this is not expected to be a problem since IPv4 and IPv6 addresses will not cause the limit to be reached, but if other types are supported by an agent, care must be taken to ensure that the sum of the lengths do not cause the limit to be exceeded.")
_TunnelInetConfigAddressType_Type = InetAddressType
_TunnelInetConfigAddressType_Object = MibTableColumn
tunnelInetConfigAddressType = _TunnelInetConfigAddressType_Object(
    (1, 3, 6, 1, 2, 1, 10, 131, 1, 1, 3, 1, 1),
    _TunnelInetConfigAddressType_Type()
)
tunnelInetConfigAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    tunnelInetConfigAddressType.setStatus("current")
if mibBuilder.loadTexts:
    tunnelInetConfigAddressType.setDescription("The address type over which the tunnel encapsulates packets.")
_TunnelInetConfigLocalAddress_Type = InetAddress
_TunnelInetConfigLocalAddress_Object = MibTableColumn
tunnelInetConfigLocalAddress = _TunnelInetConfigLocalAddress_Object(
    (1, 3, 6, 1, 2, 1, 10, 131, 1, 1, 3, 1, 2),
    _TunnelInetConfigLocalAddress_Type()
)
tunnelInetConfigLocalAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    tunnelInetConfigLocalAddress.setStatus("current")
if mibBuilder.loadTexts:
    tunnelInetConfigLocalAddress.setDescription("The address of the local endpoint of the tunnel, or 0.0.0.0 (for IPv4) or :: (for IPv6) if the device is free to choose any of its addresses at tunnel establishment time.")
_TunnelInetConfigRemoteAddress_Type = InetAddress
_TunnelInetConfigRemoteAddress_Object = MibTableColumn
tunnelInetConfigRemoteAddress = _TunnelInetConfigRemoteAddress_Object(
    (1, 3, 6, 1, 2, 1, 10, 131, 1, 1, 3, 1, 3),
    _TunnelInetConfigRemoteAddress_Type()
)
tunnelInetConfigRemoteAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    tunnelInetConfigRemoteAddress.setStatus("current")
if mibBuilder.loadTexts:
    tunnelInetConfigRemoteAddress.setDescription("The address of the remote endpoint of the tunnel.")
_TunnelInetConfigEncapsMethod_Type = IANAtunnelType
_TunnelInetConfigEncapsMethod_Object = MibTableColumn
tunnelInetConfigEncapsMethod = _TunnelInetConfigEncapsMethod_Object(
    (1, 3, 6, 1, 2, 1, 10, 131, 1, 1, 3, 1, 4),
    _TunnelInetConfigEncapsMethod_Type()
)
tunnelInetConfigEncapsMethod.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    tunnelInetConfigEncapsMethod.setStatus("current")
if mibBuilder.loadTexts:
    tunnelInetConfigEncapsMethod.setDescription("The encapsulation method used by the tunnel.")


class _TunnelInetConfigID_Type(Integer32):
    """Custom type tunnelInetConfigID based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_TunnelInetConfigID_Type.__name__ = "Integer32"
_TunnelInetConfigID_Object = MibTableColumn
tunnelInetConfigID = _TunnelInetConfigID_Object(
    (1, 3, 6, 1, 2, 1, 10, 131, 1, 1, 3, 1, 5),
    _TunnelInetConfigID_Type()
)
tunnelInetConfigID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    tunnelInetConfigID.setStatus("current")
if mibBuilder.loadTexts:
    tunnelInetConfigID.setDescription("An identifier used to distinguish between multiple tunnels of the same encapsulation method, with the same endpoints. If the encapsulation protocol only allows one tunnel per set of endpoint addresses (such as for GRE or IP-in-IP), the value of this object is 1. For encapsulation methods (such as L2F) which allow multiple parallel tunnels, the manager is responsible for choosing any ID which does not conflict with an existing row, such as choosing a random number.")
_TunnelInetConfigIfIndex_Type = InterfaceIndexOrZero
_TunnelInetConfigIfIndex_Object = MibTableColumn
tunnelInetConfigIfIndex = _TunnelInetConfigIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 131, 1, 1, 3, 1, 6),
    _TunnelInetConfigIfIndex_Type()
)
tunnelInetConfigIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tunnelInetConfigIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    tunnelInetConfigIfIndex.setDescription("If the value of tunnelInetConfigStatus for this row is active, then this object contains the value of ifIndex corresponding to the tunnel interface. A value of 0 is not legal in the active state, and means that the interface index has not yet been assigned.")
_TunnelInetConfigStatus_Type = RowStatus
_TunnelInetConfigStatus_Object = MibTableColumn
tunnelInetConfigStatus = _TunnelInetConfigStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 131, 1, 1, 3, 1, 7),
    _TunnelInetConfigStatus_Type()
)
tunnelInetConfigStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    tunnelInetConfigStatus.setStatus("current")
if mibBuilder.loadTexts:
    tunnelInetConfigStatus.setDescription("The status of this row, by which new entries may be created, or old entries deleted from this table. The agent need not support setting this object to createAndWait or notInService since there are no other writable objects in this table, and writable objects in rows of corresponding tables such as the tunnelIfTable may be modified while this row is active. To create a row in this table for an encapsulation method which does not support multiple parallel tunnels with the same endpoints, the management station should simply use a tunnelInetConfigID of 1, and set tunnelInetConfigStatus to createAndGo. For encapsulation methods such as L2F which allow multiple parallel tunnels, the management station may select a pseudo-random number to use as the tunnelInetConfigID and set tunnelInetConfigStatus to createAndGo. In the event that this ID is already in use and an inconsistentValue is returned in response to the set operation, the management station should simply select a new pseudo-random number and retry the operation. Creating a row in this table will cause an interface index to be assigned by the agent in an implementation-dependent manner, and corresponding rows will be instantiated in the ifTable and the tunnelIfTable. The status of this row will become active as soon as the agent assigns the interface index, regardless of whether the interface is operationally up. Deleting a row in this table will likewise delete the corresponding row in the ifTable and in the tunnelIfTable.")
_TunnelInetConfigStorageType_Type = StorageType
_TunnelInetConfigStorageType_Object = MibTableColumn
tunnelInetConfigStorageType = _TunnelInetConfigStorageType_Object(
    (1, 3, 6, 1, 2, 1, 10, 131, 1, 1, 3, 1, 8),
    _TunnelInetConfigStorageType_Type()
)
tunnelInetConfigStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    tunnelInetConfigStorageType.setStatus("current")
if mibBuilder.loadTexts:
    tunnelInetConfigStorageType.setDescription("The storage type of this row. If the row is permanent(4), no objects in the row need be writable.")
_TunnelMIBConformance_ObjectIdentity = ObjectIdentity
tunnelMIBConformance = _TunnelMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 131, 2)
)
_TunnelMIBCompliances_ObjectIdentity = ObjectIdentity
tunnelMIBCompliances = _TunnelMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 131, 2, 1)
)
_TunnelMIBGroups_ObjectIdentity = ObjectIdentity
tunnelMIBGroups = _TunnelMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 131, 2, 2)
)

# Managed Objects groups

tunnelMIBBasicGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 131, 2, 2, 1)
)
tunnelMIBBasicGroup.setObjects(
      *(("TUNNEL-MIB", "tunnelIfLocalAddress"),
        ("TUNNEL-MIB", "tunnelIfRemoteAddress"),
        ("TUNNEL-MIB", "tunnelIfEncapsMethod"),
        ("TUNNEL-MIB", "tunnelIfHopLimit"),
        ("TUNNEL-MIB", "tunnelIfTOS"),
        ("TUNNEL-MIB", "tunnelIfSecurity"),
        ("TUNNEL-MIB", "tunnelConfigIfIndex"),
        ("TUNNEL-MIB", "tunnelConfigStatus"))
)
if mibBuilder.loadTexts:
    tunnelMIBBasicGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    tunnelMIBBasicGroup.setDescription("A collection of objects to support basic management of IPv4 Tunnels. Since this group cannot support IPv6, it is deprecated in favor of tunnelMIBInetGroup.")

tunnelMIBInetGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 131, 2, 2, 2)
)
tunnelMIBInetGroup.setObjects(
      *(("TUNNEL-MIB", "tunnelIfAddressType"),
        ("TUNNEL-MIB", "tunnelIfLocalInetAddress"),
        ("TUNNEL-MIB", "tunnelIfRemoteInetAddress"),
        ("TUNNEL-MIB", "tunnelIfEncapsMethod"),
        ("TUNNEL-MIB", "tunnelIfEncapsLimit"),
        ("TUNNEL-MIB", "tunnelIfHopLimit"),
        ("TUNNEL-MIB", "tunnelIfTOS"),
        ("TUNNEL-MIB", "tunnelIfFlowLabel"),
        ("TUNNEL-MIB", "tunnelIfSecurity"),
        ("TUNNEL-MIB", "tunnelInetConfigIfIndex"),
        ("TUNNEL-MIB", "tunnelInetConfigStatus"),
        ("TUNNEL-MIB", "tunnelInetConfigStorageType"))
)
if mibBuilder.loadTexts:
    tunnelMIBInetGroup.setStatus("current")
if mibBuilder.loadTexts:
    tunnelMIBInetGroup.setDescription("A collection of objects to support basic management of IPv4 and IPv6 Tunnels.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

tunnelMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 10, 131, 2, 1, 1)
)
tunnelMIBCompliance.setObjects(
    ("TUNNEL-MIB", "tunnelMIBBasicGroup")
)
if mibBuilder.loadTexts:
    tunnelMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    tunnelMIBCompliance.setDescription("The (deprecated) IPv4-only compliance statement for the IP Tunnel MIB. This is deprecated in favor of tunnelMIBInetFullCompliance and tunnelMIBInetReadOnlyCompliance.")

tunnelMIBInetFullCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 10, 131, 2, 1, 2)
)
tunnelMIBInetFullCompliance.setObjects(
    ("TUNNEL-MIB", "tunnelMIBInetGroup")
)
if mibBuilder.loadTexts:
    tunnelMIBInetFullCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    tunnelMIBInetFullCompliance.setDescription("The full compliance statement for the IP Tunnel MIB.")

tunnelMIBInetReadOnlyCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 10, 131, 2, 1, 3)
)
tunnelMIBInetReadOnlyCompliance.setObjects(
    ("TUNNEL-MIB", "tunnelMIBInetGroup")
)
if mibBuilder.loadTexts:
    tunnelMIBInetReadOnlyCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    tunnelMIBInetReadOnlyCompliance.setDescription("The read-only compliance statement for the IP Tunnel MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "TUNNEL-MIB",
    **{"tunnelMIB": tunnelMIB,
       "tunnelMIBObjects": tunnelMIBObjects,
       "tunnel": tunnel,
       "tunnelIfTable": tunnelIfTable,
       "tunnelIfEntry": tunnelIfEntry,
       "tunnelIfLocalAddress": tunnelIfLocalAddress,
       "tunnelIfRemoteAddress": tunnelIfRemoteAddress,
       "tunnelIfEncapsMethod": tunnelIfEncapsMethod,
       "tunnelIfHopLimit": tunnelIfHopLimit,
       "tunnelIfSecurity": tunnelIfSecurity,
       "tunnelIfTOS": tunnelIfTOS,
       "tunnelIfFlowLabel": tunnelIfFlowLabel,
       "tunnelIfAddressType": tunnelIfAddressType,
       "tunnelIfLocalInetAddress": tunnelIfLocalInetAddress,
       "tunnelIfRemoteInetAddress": tunnelIfRemoteInetAddress,
       "tunnelIfEncapsLimit": tunnelIfEncapsLimit,
       "tunnelConfigTable": tunnelConfigTable,
       "tunnelConfigEntry": tunnelConfigEntry,
       "tunnelConfigLocalAddress": tunnelConfigLocalAddress,
       "tunnelConfigRemoteAddress": tunnelConfigRemoteAddress,
       "tunnelConfigEncapsMethod": tunnelConfigEncapsMethod,
       "tunnelConfigID": tunnelConfigID,
       "tunnelConfigIfIndex": tunnelConfigIfIndex,
       "tunnelConfigStatus": tunnelConfigStatus,
       "tunnelInetConfigTable": tunnelInetConfigTable,
       "tunnelInetConfigEntry": tunnelInetConfigEntry,
       "tunnelInetConfigAddressType": tunnelInetConfigAddressType,
       "tunnelInetConfigLocalAddress": tunnelInetConfigLocalAddress,
       "tunnelInetConfigRemoteAddress": tunnelInetConfigRemoteAddress,
       "tunnelInetConfigEncapsMethod": tunnelInetConfigEncapsMethod,
       "tunnelInetConfigID": tunnelInetConfigID,
       "tunnelInetConfigIfIndex": tunnelInetConfigIfIndex,
       "tunnelInetConfigStatus": tunnelInetConfigStatus,
       "tunnelInetConfigStorageType": tunnelInetConfigStorageType,
       "tunnelMIBConformance": tunnelMIBConformance,
       "tunnelMIBCompliances": tunnelMIBCompliances,
       "tunnelMIBCompliance": tunnelMIBCompliance,
       "tunnelMIBInetFullCompliance": tunnelMIBInetFullCompliance,
       "tunnelMIBInetReadOnlyCompliance": tunnelMIBInetReadOnlyCompliance,
       "tunnelMIBGroups": tunnelMIBGroups,
       "tunnelMIBBasicGroup": tunnelMIBBasicGroup,
       "tunnelMIBInetGroup": tunnelMIBInetGroup}
)
