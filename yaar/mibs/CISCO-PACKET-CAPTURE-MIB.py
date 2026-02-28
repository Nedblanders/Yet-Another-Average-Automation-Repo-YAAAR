# SNMP MIB module (CISCO-PACKET-CAPTURE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-PACKET-CAPTURE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:55:36 2026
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

(VlanIndex,) = mibBuilder.importSymbols(
    "CISCO-VTP-MIB",
    "VlanIndex")

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

(InetAddress,
 InetAddressPrefixLength,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressPrefixLength",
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

(DateAndTime,
 DisplayString,
 MacAddress,
 PhysAddress,
 RowStatus,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

ciscoPacketCaptureMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 602)
)
if mibBuilder.loadTexts:
    ciscoPacketCaptureMIB.setRevisions(
        ("2008-07-07 00:00",
         "2007-01-03 00:00")
    )
if mibBuilder.loadTexts:
    ciscoPacketCaptureMIB.setLastUpdated("200807070000Z")
if mibBuilder.loadTexts:
    ciscoPacketCaptureMIB.setOrganization("Cisco System, Inc.")
if mibBuilder.loadTexts:
    ciscoPacketCaptureMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoPacketCaptureMIB.setDescription("The MIB module for the management of packet capture feature.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiscoPacketCaptureFilterCriteria(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("source", 1),
          ("dest", 2))
    )

    if mibBuilder.loadTexts:
        description = "Filter criteria to specify if packets will be captured based on source or destination addresses. source: packets will be captured based on source address. dest : packets will be captured based on destination address."


# MIB Managed Objects in the order of their OIDs

_CpcMIBNotification_ObjectIdentity = ObjectIdentity
cpcMIBNotification = _CpcMIBNotification_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 0)
)
_CpcMIBObjects_ObjectIdentity = ObjectIdentity
cpcMIBObjects = _CpcMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1)
)
_CpcGenericConfig_ObjectIdentity = ObjectIdentity
cpcGenericConfig = _CpcGenericConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 1)
)
_CpcMaxSessionAllowed_Type = Unsigned32
_CpcMaxSessionAllowed_Object = MibScalar
cpcMaxSessionAllowed = _CpcMaxSessionAllowed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 1, 1),
    _CpcMaxSessionAllowed_Type()
)
cpcMaxSessionAllowed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpcMaxSessionAllowed.setStatus("current")
if mibBuilder.loadTexts:
    cpcMaxSessionAllowed.setDescription("The maximum number of packet capture sessions allowed in cpcSessionConfigTable. A value of zero indicates no limitation on the number of configurable sessions.")
_CpcSessionConfigTable_Object = MibTable
cpcSessionConfigTable = _CpcSessionConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cpcSessionConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cpcSessionConfigTable.setDescription("A table of configuration to be used in the packet capture sessions. This entry may be modified if value of corresponding instance of cpcSessionConfigStatus is 'active'.")
_CpcSessionConfigEntry_Object = MibTableRow
cpcSessionConfigEntry = _CpcSessionConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 1, 2, 1)
)
cpcSessionConfigEntry.setIndexNames(
    (0, "CISCO-PACKET-CAPTURE-MIB", "cpcSessionId"),
)
if mibBuilder.loadTexts:
    cpcSessionConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpcSessionConfigEntry.setDescription("An entry containing management information of a packet capture session.")


class _CpcSessionId_Type(Unsigned32):
    """Custom type cpcSessionId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CpcSessionId_Type.__name__ = "Unsigned32"
_CpcSessionId_Object = MibTableColumn
cpcSessionId = _CpcSessionId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 1, 2, 1, 1),
    _CpcSessionId_Type()
)
cpcSessionId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpcSessionId.setStatus("current")
if mibBuilder.loadTexts:
    cpcSessionId.setDescription("An unique number which represents a session.")


class _CpcSessionOperStatus_Type(Integer32):
    """Custom type cpcSessionOperStatus based on Integer32"""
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
        *(("other", 1),
          ("inProgress", 2),
          ("completed", 3),
          ("stopped", 4),
          ("storageFull", 5),
          ("bufferFull", 6))
    )


_CpcSessionOperStatus_Type.__name__ = "Integer32"
_CpcSessionOperStatus_Object = MibTableColumn
cpcSessionOperStatus = _CpcSessionOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 1, 2, 1, 2),
    _CpcSessionOperStatus_Type()
)
cpcSessionOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpcSessionOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpcSessionOperStatus.setDescription("Operational status of a packet capture session. other : none of the following. inProgress : packet capture session is in progress. completed : number of captured frames has reached the value of corresponding instance of cpcSessionPacketLimits. stopped : packet capture session was administratively stopped. storageFull: storage device is full. bufferFull : storage buffer is full.")
_CpcSessionDestFileName_Type = SnmpAdminString
_CpcSessionDestFileName_Object = MibTableColumn
cpcSessionDestFileName = _CpcSessionDestFileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 1, 2, 1, 3),
    _CpcSessionDestFileName_Type()
)
cpcSessionDestFileName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpcSessionDestFileName.setStatus("current")
if mibBuilder.loadTexts:
    cpcSessionDestFileName.setDescription("The destination file name used to store the captured frames. Value of this object must be specified in the format of <device>:<filename> for local location, or <protocol>://<server>/<filename> for network location. This object may not be modified if value of the corresponding instance of cpcSessionOperStatus is 'inProgress' or the value of cpcBufferOperStatus of an instance entry with same cpcSessionId in cpcBufferConfigEntry is 'exporting'.")


class _CpcSessionPacketLength_Type(Unsigned32):
    """Custom type cpcSessionPacketLength based on Unsigned32"""
    defaultValue = 0


_CpcSessionPacketLength_Type.__name__ = "Unsigned32"
_CpcSessionPacketLength_Object = MibTableColumn
cpcSessionPacketLength = _CpcSessionPacketLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 1, 2, 1, 4),
    _CpcSessionPacketLength_Type()
)
cpcSessionPacketLength.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpcSessionPacketLength.setStatus("current")
if mibBuilder.loadTexts:
    cpcSessionPacketLength.setUnits("octets")
if mibBuilder.loadTexts:
    cpcSessionPacketLength.setDescription("The length of packet to be captured by this session. If the length of an actual packet is greater than the value of this object, the session will only capture the first number of bytes specified by this object. A value zero for this object indicates that the entire packet will be captured. This object may not be modified if value of the corresponding instance of cpcSessionOperStatus is 'inProgress'.")


class _CpcSessionPacketLimits_Type(Unsigned32):
    """Custom type cpcSessionPacketLimits based on Unsigned32"""
    defaultValue = 0


_CpcSessionPacketLimits_Type.__name__ = "Unsigned32"
_CpcSessionPacketLimits_Object = MibTableColumn
cpcSessionPacketLimits = _CpcSessionPacketLimits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 1, 2, 1, 5),
    _CpcSessionPacketLimits_Type()
)
cpcSessionPacketLimits.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpcSessionPacketLimits.setStatus("current")
if mibBuilder.loadTexts:
    cpcSessionPacketLimits.setUnits("packets")
if mibBuilder.loadTexts:
    cpcSessionPacketLimits.setDescription("The number of packets to be captured by this session. A value of zero for this object indicates that there is no limitation. When the value of this object is zero, the session remains 'inProgress' until it is administratively stopped or the storage is full. This object may not be modified if value of the corresponding instance of cpcSessionOperStatus is 'inProgress'.")


class _CpcSessionAction_Type(Integer32):
    """Custom type cpcSessionAction based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("start", 1),
          ("stop", 2))
    )


_CpcSessionAction_Type.__name__ = "Integer32"
_CpcSessionAction_Object = MibTableColumn
cpcSessionAction = _CpcSessionAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 1, 2, 1, 6),
    _CpcSessionAction_Type()
)
cpcSessionAction.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpcSessionAction.setStatus("current")
if mibBuilder.loadTexts:
    cpcSessionAction.setDescription("The action control for this capture session. Setting this object to 'start' causes the capture session to be started if it is not running. Setting this object to 'stop' terminates the capturing session if it is running. The value of this object will be changed to 'stop' when value of the corresponding instance of cpcSessionOperStatus leaves from 'inProgress' to other status. This object may only be set when the corresponding instance value of cpcSessionConfigStatus is 'active'.")
_CpcSessionConfigStatus_Type = RowStatus
_CpcSessionConfigStatus_Object = MibTableColumn
cpcSessionConfigStatus = _CpcSessionConfigStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 1, 2, 1, 7),
    _CpcSessionConfigStatus_Type()
)
cpcSessionConfigStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpcSessionConfigStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpcSessionConfigStatus.setDescription("The status of this conceptual row.")


class _CpcSessionPacketRateLimit_Type(Unsigned32):
    """Custom type cpcSessionPacketRateLimit based on Unsigned32"""
    defaultValue = 10000


_CpcSessionPacketRateLimit_Type.__name__ = "Unsigned32"
_CpcSessionPacketRateLimit_Object = MibTableColumn
cpcSessionPacketRateLimit = _CpcSessionPacketRateLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 1, 2, 1, 8),
    _CpcSessionPacketRateLimit_Type()
)
cpcSessionPacketRateLimit.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpcSessionPacketRateLimit.setStatus("current")
if mibBuilder.loadTexts:
    cpcSessionPacketRateLimit.setUnits("packets per second")
if mibBuilder.loadTexts:
    cpcSessionPacketRateLimit.setDescription("Rate limit for this session. Only packets within the rate may be captured. A value of zero for this object indicates that there is no rate limitation. This object may not be modified if value of the corresponding instance of cpcSessionOperStatus is 'inProgress'.")


class _CpcSessionDescr_Type(SnmpAdminString):
    """Custom type cpcSessionDescr based on SnmpAdminString"""
    defaultValue = OctetString("")


_CpcSessionDescr_Type.__name__ = "SnmpAdminString"
_CpcSessionDescr_Object = MibTableColumn
cpcSessionDescr = _CpcSessionDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 1, 2, 1, 9),
    _CpcSessionDescr_Type()
)
cpcSessionDescr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpcSessionDescr.setStatus("current")
if mibBuilder.loadTexts:
    cpcSessionDescr.setDescription("Provides description of this session.")
_CpcSessionMaxSources_Type = Unsigned32
_CpcSessionMaxSources_Object = MibScalar
cpcSessionMaxSources = _CpcSessionMaxSources_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 1, 3),
    _CpcSessionMaxSources_Type()
)
cpcSessionMaxSources.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpcSessionMaxSources.setStatus("current")
if mibBuilder.loadTexts:
    cpcSessionMaxSources.setDescription("The maximum number of entries allowed in cpcCaptureSourceIfTable for a packet capture session. A value of zero indicates no limitation on the number of configurable sources.")
_CpcCaptureSourceIfTable_Object = MibTable
cpcCaptureSourceIfTable = _CpcCaptureSourceIfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 1, 4)
)
if mibBuilder.loadTexts:
    cpcCaptureSourceIfTable.setStatus("current")
if mibBuilder.loadTexts:
    cpcCaptureSourceIfTable.setDescription("A table of interface information to be used in the packet capture session.")
_CpcCaptureSourceIfEntry_Object = MibTableRow
cpcCaptureSourceIfEntry = _CpcCaptureSourceIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 1, 4, 1)
)
cpcCaptureSourceIfEntry.setIndexNames(
    (0, "CISCO-PACKET-CAPTURE-MIB", "cpcSessionId"),
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cpcCaptureSourceIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpcCaptureSourceIfEntry.setDescription("An entry containing interface related management information for a packet capture session. The entry is created and deleted by using cpcCaptureSourceIfStatus object. The entry may not be modified, added or deleted when the corresponding value of cpcSessionOperStatus is 'inProgress'.")


class _CpcCaptureSourceIfDirection_Type(Integer32):
    """Custom type cpcCaptureSourceIfDirection based on Integer32"""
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
        *(("rx", 1),
          ("tx", 2),
          ("both", 3))
    )


_CpcCaptureSourceIfDirection_Type.__name__ = "Integer32"
_CpcCaptureSourceIfDirection_Object = MibTableColumn
cpcCaptureSourceIfDirection = _CpcCaptureSourceIfDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 1, 4, 1, 1),
    _CpcCaptureSourceIfDirection_Type()
)
cpcCaptureSourceIfDirection.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpcCaptureSourceIfDirection.setStatus("current")
if mibBuilder.loadTexts:
    cpcCaptureSourceIfDirection.setDescription("The direction of traffic to be captured. rx : Only ingress traffic will be captured. tx : Only egress traffic will be captured. both: Traffic from both directions will be captured. This object may be modified if value of the corresponding instance of cpcCaptureSourceIfStatus is 'active'.")
_CpcCaptureSourceIfStatus_Type = RowStatus
_CpcCaptureSourceIfStatus_Object = MibTableColumn
cpcCaptureSourceIfStatus = _CpcCaptureSourceIfStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 1, 4, 1, 2),
    _CpcCaptureSourceIfStatus_Type()
)
cpcCaptureSourceIfStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpcCaptureSourceIfStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpcCaptureSourceIfStatus.setDescription("The status of this conceptual row.")
_CpcFilterConfig_ObjectIdentity = ObjectIdentity
cpcFilterConfig = _CpcFilterConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2)
)
_CpcMaxFilterAllowed_Type = Unsigned32
_CpcMaxFilterAllowed_Object = MibScalar
cpcMaxFilterAllowed = _CpcMaxFilterAllowed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2, 1),
    _CpcMaxFilterAllowed_Type()
)
cpcMaxFilterAllowed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpcMaxFilterAllowed.setStatus("current")
if mibBuilder.loadTexts:
    cpcMaxFilterAllowed.setDescription("The maximum number of filters allowed in a packet capture session. Value of zero indicates that there is no limitation.")
_CpcMacFilterTable_Object = MibTable
cpcMacFilterTable = _CpcMacFilterTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cpcMacFilterTable.setStatus("current")
if mibBuilder.loadTexts:
    cpcMacFilterTable.setDescription("A table of MAC filter information to be used in the packet capture session.")
_CpcMacFilterEntry_Object = MibTableRow
cpcMacFilterEntry = _CpcMacFilterEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2, 2, 1)
)
cpcMacFilterEntry.setIndexNames(
    (0, "CISCO-PACKET-CAPTURE-MIB", "cpcSessionId"),
    (0, "CISCO-PACKET-CAPTURE-MIB", "cpcMacFilterMacAddress"),
    (0, "CISCO-PACKET-CAPTURE-MIB", "cpcMacFilterCriteria"),
)
if mibBuilder.loadTexts:
    cpcMacFilterEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpcMacFilterEntry.setDescription("An entry containing management information about a packet capture filter based on MAC address. The entry is created or deleted by using cpcMacFilterRowStatus object. The entry may not be modified, created or deleted when the corresponding value of cpcSessionOperStatus is 'inProgress'.")
_CpcMacFilterMacAddress_Type = MacAddress
_CpcMacFilterMacAddress_Object = MibTableColumn
cpcMacFilterMacAddress = _CpcMacFilterMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2, 2, 1, 1),
    _CpcMacFilterMacAddress_Type()
)
cpcMacFilterMacAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpcMacFilterMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    cpcMacFilterMacAddress.setDescription("The filtered MAC address. Incorporated with the corresponding instance value of crcMacFilterCriteria, packet capture will capture packets sending from or to the address specified by this object.")
_CpcMacFilterCriteria_Type = CiscoPacketCaptureFilterCriteria
_CpcMacFilterCriteria_Object = MibTableColumn
cpcMacFilterCriteria = _CpcMacFilterCriteria_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2, 2, 1, 2),
    _CpcMacFilterCriteria_Type()
)
cpcMacFilterCriteria.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpcMacFilterCriteria.setStatus("current")
if mibBuilder.loadTexts:
    cpcMacFilterCriteria.setDescription("The filter criteria of the entry.")
_CpcMacFilterRowStatus_Type = RowStatus
_CpcMacFilterRowStatus_Object = MibTableColumn
cpcMacFilterRowStatus = _CpcMacFilterRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2, 2, 1, 3),
    _CpcMacFilterRowStatus_Type()
)
cpcMacFilterRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpcMacFilterRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpcMacFilterRowStatus.setDescription("The status of this conceptual row.")
_CpcIpFilterTable_Object = MibTable
cpcIpFilterTable = _CpcIpFilterTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2, 3)
)
if mibBuilder.loadTexts:
    cpcIpFilterTable.setStatus("current")
if mibBuilder.loadTexts:
    cpcIpFilterTable.setDescription("A table of IP filter information to be used in the packet capture session.")
_CpcIpFilterEntry_Object = MibTableRow
cpcIpFilterEntry = _CpcIpFilterEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2, 3, 1)
)
cpcIpFilterEntry.setIndexNames(
    (0, "CISCO-PACKET-CAPTURE-MIB", "cpcSessionId"),
    (0, "CISCO-PACKET-CAPTURE-MIB", "cpcIpFilterAddressType"),
    (0, "CISCO-PACKET-CAPTURE-MIB", "cpcIpFilterAddress"),
    (0, "CISCO-PACKET-CAPTURE-MIB", "cpcIpFilterCriteria"),
)
if mibBuilder.loadTexts:
    cpcIpFilterEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpcIpFilterEntry.setDescription("An entry containing management information if IP based packet capture filter for the packet capture session. The entry can be created or deleted by using cpcIpFilterRowStatus object. The entry may not be modified, created or deleted when value of the corresponding instance of cpcSessionOperStatus is 'inProgress'.")
_CpcIpFilterAddressType_Type = InetAddressType
_CpcIpFilterAddressType_Object = MibTableColumn
cpcIpFilterAddressType = _CpcIpFilterAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2, 3, 1, 1),
    _CpcIpFilterAddressType_Type()
)
cpcIpFilterAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpcIpFilterAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cpcIpFilterAddressType.setDescription("The type of Internet address is configured in this packet capture filter.")


class _CpcIpFilterAddress_Type(InetAddress):
    """Custom type cpcIpFilterAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CpcIpFilterAddress_Type.__name__ = "InetAddress"
_CpcIpFilterAddress_Object = MibTableColumn
cpcIpFilterAddress = _CpcIpFilterAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2, 3, 1, 2),
    _CpcIpFilterAddress_Type()
)
cpcIpFilterAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpcIpFilterAddress.setStatus("current")
if mibBuilder.loadTexts:
    cpcIpFilterAddress.setDescription("The Internet address for the filter. The type of this address is determined by the value of the cpcIpFilterAddressType object. The cpcIpFilterAddress may not be empty due to the SIZE restriction. Incorporated with the corresponding instance value of cpcIpFilterCriteria, packet capture will capture packets sending to or from the address specified by this object.")
_CpcIpFilterCriteria_Type = CiscoPacketCaptureFilterCriteria
_CpcIpFilterCriteria_Object = MibTableColumn
cpcIpFilterCriteria = _CpcIpFilterCriteria_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2, 3, 1, 3),
    _CpcIpFilterCriteria_Type()
)
cpcIpFilterCriteria.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpcIpFilterCriteria.setStatus("current")
if mibBuilder.loadTexts:
    cpcIpFilterCriteria.setDescription("The filter criteria of the entry.")
_CpcIpFilterMask_Type = InetAddressPrefixLength
_CpcIpFilterMask_Object = MibTableColumn
cpcIpFilterMask = _CpcIpFilterMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2, 3, 1, 4),
    _CpcIpFilterMask_Type()
)
cpcIpFilterMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpcIpFilterMask.setStatus("current")
if mibBuilder.loadTexts:
    cpcIpFilterMask.setDescription("The prefix length value associated with the corresponding cpcIpFilterAddress. The value of zero indicates that no IP mask is associated with the corresponding cpcIpFilterAddress. This object may be modified while value of the corresponding instance of cpcIpFilterRowStatus is 'active'.")
_CpcIpFilterRowStatus_Type = RowStatus
_CpcIpFilterRowStatus_Object = MibTableColumn
cpcIpFilterRowStatus = _CpcIpFilterRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2, 3, 1, 5),
    _CpcIpFilterRowStatus_Type()
)
cpcIpFilterRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpcIpFilterRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpcIpFilterRowStatus.setDescription("The status of this conceptual row.")
_CpcMaxMacFilterAllowed_Type = Unsigned32
_CpcMaxMacFilterAllowed_Object = MibScalar
cpcMaxMacFilterAllowed = _CpcMaxMacFilterAllowed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2, 4),
    _CpcMaxMacFilterAllowed_Type()
)
cpcMaxMacFilterAllowed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpcMaxMacFilterAllowed.setStatus("current")
if mibBuilder.loadTexts:
    cpcMaxMacFilterAllowed.setDescription("The maximum number of filters allowed in cpcMacFilterTable for each packet capture session. Once the number of entries in cpcMacFilterTable reaches the value of this object, if users need to create a new entry in cpcMacFilteTable, an existing entry must be removed first. Value of zero indicates that there is no limitation.")
_CpcMaxIpFilterAllowed_Type = Unsigned32
_CpcMaxIpFilterAllowed_Object = MibScalar
cpcMaxIpFilterAllowed = _CpcMaxIpFilterAllowed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2, 5),
    _CpcMaxIpFilterAllowed_Type()
)
cpcMaxIpFilterAllowed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpcMaxIpFilterAllowed.setStatus("current")
if mibBuilder.loadTexts:
    cpcMaxIpFilterAllowed.setDescription("The maximum number of IP filter allowed in cpcIpFilterTable for each packet capture session. Once the number of entries in cpcIpFilterTable reaches the value of this object, if users need to create a new entry in cpcIpFilterTable, an existing entry must be removed first. Value of zero indicates that there is no limitation.")
_CpcPacketLengthFilterTable_Object = MibTable
cpcPacketLengthFilterTable = _CpcPacketLengthFilterTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2, 6)
)
if mibBuilder.loadTexts:
    cpcPacketLengthFilterTable.setStatus("current")
if mibBuilder.loadTexts:
    cpcPacketLengthFilterTable.setDescription("A table of packet length filter configuration to be used in the packet capture sessions.")
_CpcPacketLengthFilterEntry_Object = MibTableRow
cpcPacketLengthFilterEntry = _CpcPacketLengthFilterEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2, 6, 1)
)
cpcPacketLengthFilterEntry.setIndexNames(
    (0, "CISCO-PACKET-CAPTURE-MIB", "cpcSessionId"),
)
if mibBuilder.loadTexts:
    cpcPacketLengthFilterEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpcPacketLengthFilterEntry.setDescription("An entry contains management information about a packet capture filter based on packet length. A row is created for each entry in cpcSessionConfigTable. This entry may not be modified if value of the corresponding instance of cpcSessionOperStatus is 'inProgress'.")
_CpcPacketLengthFilterMin_Type = Unsigned32
_CpcPacketLengthFilterMin_Object = MibTableColumn
cpcPacketLengthFilterMin = _CpcPacketLengthFilterMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2, 6, 1, 1),
    _CpcPacketLengthFilterMin_Type()
)
cpcPacketLengthFilterMin.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpcPacketLengthFilterMin.setStatus("current")
if mibBuilder.loadTexts:
    cpcPacketLengthFilterMin.setUnits("bytes")
if mibBuilder.loadTexts:
    cpcPacketLengthFilterMin.setDescription("This object specifies the minimum length of the packet to be captured. Packets having length smaller than this value will not be captured. A zero value means there is no minimum length limit. The value of cpcPacketLengthFilterMax object should not be less than that of cpcPacketLengthFilterMin object in the same row when both values are non zero.")
_CpcPacketLengthFilterMax_Type = Unsigned32
_CpcPacketLengthFilterMax_Object = MibTableColumn
cpcPacketLengthFilterMax = _CpcPacketLengthFilterMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2, 6, 1, 2),
    _CpcPacketLengthFilterMax_Type()
)
cpcPacketLengthFilterMax.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpcPacketLengthFilterMax.setStatus("current")
if mibBuilder.loadTexts:
    cpcPacketLengthFilterMax.setUnits("bytes")
if mibBuilder.loadTexts:
    cpcPacketLengthFilterMax.setDescription("This object specifies the maximum length of the packet to be captured. Packets having length bigger than this value will not be captured. A zero value means there is no maximum length limit. The value of cpcPacketLengthFilterMax object should not be less than that of cpcPacketLengthFilterMin object in the same row when both values are non zero.")
_CpcMaxEthertypeFilterAllowed_Type = Unsigned32
_CpcMaxEthertypeFilterAllowed_Object = MibScalar
cpcMaxEthertypeFilterAllowed = _CpcMaxEthertypeFilterAllowed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2, 7),
    _CpcMaxEthertypeFilterAllowed_Type()
)
cpcMaxEthertypeFilterAllowed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpcMaxEthertypeFilterAllowed.setStatus("current")
if mibBuilder.loadTexts:
    cpcMaxEthertypeFilterAllowed.setDescription("The maximum number of filters allowed in cpcEthertypeFilterTable for each packet capture session. Value of zero indicates that there is no limitation.")
_CpcEthertypeFilterTable_Object = MibTable
cpcEthertypeFilterTable = _CpcEthertypeFilterTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2, 8)
)
if mibBuilder.loadTexts:
    cpcEthertypeFilterTable.setStatus("current")
if mibBuilder.loadTexts:
    cpcEthertypeFilterTable.setDescription("This table lists Ethertype filter configuration to be used in the packet capture sessions.")
_CpcEthertypeFilterEntry_Object = MibTableRow
cpcEthertypeFilterEntry = _CpcEthertypeFilterEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2, 8, 1)
)
cpcEthertypeFilterEntry.setIndexNames(
    (0, "CISCO-PACKET-CAPTURE-MIB", "cpcSessionId"),
    (0, "CISCO-PACKET-CAPTURE-MIB", "cpcEthertypeFilterValue"),
)
if mibBuilder.loadTexts:
    cpcEthertypeFilterEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpcEthertypeFilterEntry.setDescription("An entry contains management information about a packet capture filter based on Ethertype. This entry may not be modified if value of the corresponding instance of cpcSessionOperStatus is 'inProgress'.")


class _CpcEthertypeFilterValue_Type(Integer32):
    """Custom type cpcEthertypeFilterValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CpcEthertypeFilterValue_Type.__name__ = "Integer32"
_CpcEthertypeFilterValue_Object = MibTableColumn
cpcEthertypeFilterValue = _CpcEthertypeFilterValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2, 8, 1, 1),
    _CpcEthertypeFilterValue_Type()
)
cpcEthertypeFilterValue.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpcEthertypeFilterValue.setStatus("current")
if mibBuilder.loadTexts:
    cpcEthertypeFilterValue.setDescription("The ethertype value to indicate which packet to be captured.")
_CpcEthertypeFilterStatus_Type = RowStatus
_CpcEthertypeFilterStatus_Object = MibTableColumn
cpcEthertypeFilterStatus = _CpcEthertypeFilterStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2, 8, 1, 2),
    _CpcEthertypeFilterStatus_Type()
)
cpcEthertypeFilterStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpcEthertypeFilterStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpcEthertypeFilterStatus.setDescription("This object specifies the status of this conceptual row and is used to manage creation, and deletion of entries in this table. Whenever the current number of rows is equal to the value of cpcMaxEthertypeFilterAllowed, setting RowStatus of a new row to 'createAndGo' or 'createAndWait' should fail with an 'inconsistentValue' error. That is, to create another row, an existing row must be deleted via either setting its RowStatus object to 'destroy' or alternatively via the CLI.")
_CpcMaxVlanFilterAllowed_Type = Unsigned32
_CpcMaxVlanFilterAllowed_Object = MibScalar
cpcMaxVlanFilterAllowed = _CpcMaxVlanFilterAllowed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2, 9),
    _CpcMaxVlanFilterAllowed_Type()
)
cpcMaxVlanFilterAllowed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpcMaxVlanFilterAllowed.setStatus("current")
if mibBuilder.loadTexts:
    cpcMaxVlanFilterAllowed.setDescription("The maximum number of filters allowed in cpcVlanFilterTable for each packet capture session. Value of zero indicates that there is no limitation.")
_CpcVlanFilterTable_Object = MibTable
cpcVlanFilterTable = _CpcVlanFilterTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2, 10)
)
if mibBuilder.loadTexts:
    cpcVlanFilterTable.setStatus("current")
if mibBuilder.loadTexts:
    cpcVlanFilterTable.setDescription("A table of VLAN filter information to be used in packet capture sessions.")
_CpcVlanFilterEntry_Object = MibTableRow
cpcVlanFilterEntry = _CpcVlanFilterEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2, 10, 1)
)
cpcVlanFilterEntry.setIndexNames(
    (0, "CISCO-PACKET-CAPTURE-MIB", "cpcSessionId"),
    (0, "CISCO-PACKET-CAPTURE-MIB", "cpcVlanFilterVlanIndex"),
)
if mibBuilder.loadTexts:
    cpcVlanFilterEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpcVlanFilterEntry.setDescription("An entry contains management information about a packet capture filter based on VLAN. The entry is created or deleted using cpcVlanFilterRowStatus object. This entry may not be modified if value of the corresponding instance of cpcSessionOperStatus is 'inProgress'.")
_CpcVlanFilterVlanIndex_Type = VlanIndex
_CpcVlanFilterVlanIndex_Object = MibTableColumn
cpcVlanFilterVlanIndex = _CpcVlanFilterVlanIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2, 10, 1, 1),
    _CpcVlanFilterVlanIndex_Type()
)
cpcVlanFilterVlanIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpcVlanFilterVlanIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpcVlanFilterVlanIndex.setDescription("The VLAN index value of this filter.")
_CpcVlanFilterRowStatus_Type = RowStatus
_CpcVlanFilterRowStatus_Object = MibTableColumn
cpcVlanFilterRowStatus = _CpcVlanFilterRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2, 10, 1, 2),
    _CpcVlanFilterRowStatus_Type()
)
cpcVlanFilterRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpcVlanFilterRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpcVlanFilterRowStatus.setDescription("This object specifies the status of this conceptual row and is used to manage creation, and deletion of entries in this table. Whenever the current number of rows is equal to the value of cpcMaxVlanFilterAllowed, setting RowStatus of a new row to 'createAndGo' or 'createAndWait' should fail with an 'inconsistentValue' error. That is, to create another row, an existing row must be deleted via either setting its RowStatus object to 'destroy' or alternatively via the CLI.")
_CpcMaxAccessGroupFilterAllowed_Type = Unsigned32
_CpcMaxAccessGroupFilterAllowed_Object = MibScalar
cpcMaxAccessGroupFilterAllowed = _CpcMaxAccessGroupFilterAllowed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2, 11),
    _CpcMaxAccessGroupFilterAllowed_Type()
)
cpcMaxAccessGroupFilterAllowed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpcMaxAccessGroupFilterAllowed.setStatus("current")
if mibBuilder.loadTexts:
    cpcMaxAccessGroupFilterAllowed.setDescription("The maximum number of filters allowed in cpcAccessGroupFilterTable for each packet capture session. Value of zero indicates that there is no limitation.")
_CpcAccessGroupFilterTable_Object = MibTable
cpcAccessGroupFilterTable = _CpcAccessGroupFilterTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2, 12)
)
if mibBuilder.loadTexts:
    cpcAccessGroupFilterTable.setStatus("current")
if mibBuilder.loadTexts:
    cpcAccessGroupFilterTable.setDescription("A table of Access-Group filter information to be used in packet capture sessions.")
_CpcAccessGroupFilterEntry_Object = MibTableRow
cpcAccessGroupFilterEntry = _CpcAccessGroupFilterEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2, 12, 1)
)
cpcAccessGroupFilterEntry.setIndexNames(
    (0, "CISCO-PACKET-CAPTURE-MIB", "cpcSessionId"),
    (0, "CISCO-PACKET-CAPTURE-MIB", "cpcAccessGroupFilterType"),
    (1, "CISCO-PACKET-CAPTURE-MIB", "cpcAccessGroupFilterName"),
)
if mibBuilder.loadTexts:
    cpcAccessGroupFilterEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpcAccessGroupFilterEntry.setDescription("An entry contains management information about a packet capture filter based on Access-Group number or name. The entry is created or deleted using cpcAccessGroupFilterStatus object. This entry may not be modified if value of the corresponding instance of cpcSessionOperStatus is 'inProgress'.")


class _CpcAccessGroupFilterType_Type(Integer32):
    """Custom type cpcAccessGroupFilterType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("hardware", 1),
          ("software", 2))
    )


_CpcAccessGroupFilterType_Type.__name__ = "Integer32"
_CpcAccessGroupFilterType_Object = MibTableColumn
cpcAccessGroupFilterType = _CpcAccessGroupFilterType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2, 12, 1, 1),
    _CpcAccessGroupFilterType_Type()
)
cpcAccessGroupFilterType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpcAccessGroupFilterType.setStatus("current")
if mibBuilder.loadTexts:
    cpcAccessGroupFilterType.setDescription("The way the ACL denoted by cpcAccessGroupFilterName is applied to the packets. hardware: hardware based software: software based.")


class _CpcAccessGroupFilterName_Type(SnmpAdminString):
    """Custom type cpcAccessGroupFilterName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 99),
    )


_CpcAccessGroupFilterName_Type.__name__ = "SnmpAdminString"
_CpcAccessGroupFilterName_Object = MibTableColumn
cpcAccessGroupFilterName = _CpcAccessGroupFilterName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2, 12, 1, 2),
    _CpcAccessGroupFilterName_Type()
)
cpcAccessGroupFilterName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpcAccessGroupFilterName.setStatus("current")
if mibBuilder.loadTexts:
    cpcAccessGroupFilterName.setDescription("The ACL name or ACL number used in this package capture filter.")
_CpcAccessGroupFilterStatus_Type = RowStatus
_CpcAccessGroupFilterStatus_Object = MibTableColumn
cpcAccessGroupFilterStatus = _CpcAccessGroupFilterStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 2, 12, 1, 3),
    _CpcAccessGroupFilterStatus_Type()
)
cpcAccessGroupFilterStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpcAccessGroupFilterStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpcAccessGroupFilterStatus.setDescription("This object specifies the status of this conceptual row and is used to manage creation, and deletion of entries in this table. Whenever the current number of rows is equal to the value of cpcMaxAccessGroupFilterAllowed, setting RowStatus of a new row to 'createAndGo' or 'createAndWait' should fail with an 'inconsistentValue' error. That is, to create another row, an existing row must be deleted via either setting its RowStatus object to 'destroy' or alternatively via the CLI.")
_CpcBufferConfig_ObjectIdentity = ObjectIdentity
cpcBufferConfig = _CpcBufferConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 3)
)
_CpcBufferConfigTable_Object = MibTable
cpcBufferConfigTable = _CpcBufferConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cpcBufferConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cpcBufferConfigTable.setDescription("A table of buffer configuration and controls for packet capture sessions.")
_CpcBufferConfigEntry_Object = MibTableRow
cpcBufferConfigEntry = _CpcBufferConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 3, 1, 1)
)
cpcBufferConfigEntry.setIndexNames(
    (0, "CISCO-PACKET-CAPTURE-MIB", "cpcSessionId"),
)
if mibBuilder.loadTexts:
    cpcBufferConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpcBufferConfigEntry.setDescription("An entry contains management information for a packet capture session's buffer. An entry is created corresponding to each entry in cpcSessionConfigTable. This entry may not be modified if value of the corresponding instance of cpcSessionOperStatus is 'inProgress'.")


class _CpcBufferType_Type(Integer32):
    """Custom type cpcBufferType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("linear", 1),
          ("circular", 2))
    )


_CpcBufferType_Type.__name__ = "Integer32"
_CpcBufferType_Object = MibTableColumn
cpcBufferType = _CpcBufferType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 3, 1, 1, 1),
    _CpcBufferType_Type()
)
cpcBufferType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpcBufferType.setStatus("current")
if mibBuilder.loadTexts:
    cpcBufferType.setDescription("Type of the buffer for a packet capture session. linear : captured packets will be kept in the buffer one after the other. If there is no available space in the buffer, packet capture session will stop and value of the corresponding instance of cpcSessionOperStatus is set to 'bufferFull'. circular: If there is no space to store a captured packet completely, the oldest packet in the buffer will be overwritten.")
_CpcBufferSize_Type = Unsigned32
_CpcBufferSize_Object = MibTableColumn
cpcBufferSize = _CpcBufferSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 3, 1, 1, 2),
    _CpcBufferSize_Type()
)
cpcBufferSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpcBufferSize.setStatus("current")
if mibBuilder.loadTexts:
    cpcBufferSize.setUnits("Kilo-bytes")
if mibBuilder.loadTexts:
    cpcBufferSize.setDescription("Size of the buffer for a packet capture session. A value zero for this object indicates that there is no limitation.")


class _CpcBufferAction_Type(Integer32):
    """Custom type cpcBufferAction based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("noAction", 1),
          ("clear", 2),
          ("export", 3))
    )


_CpcBufferAction_Type.__name__ = "Integer32"
_CpcBufferAction_Object = MibTableColumn
cpcBufferAction = _CpcBufferAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 3, 1, 1, 3),
    _CpcBufferAction_Type()
)
cpcBufferAction.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpcBufferAction.setStatus("current")
if mibBuilder.loadTexts:
    cpcBufferAction.setDescription("The action control for this packet capture session buffer. noAction: no action (do nothing). clear: clear this capture buffer. export: exporting the buffer contents to the storage specified by cpcSessionDestFileName of cpcSessionConfigEntry with the same cpcSessionId value. When the value is set to 'noAction', no operation is performed. When read, the value 'noAction' is always returned.")


class _CpcBufferOperStatus_Type(Integer32):
    """Custom type cpcBufferOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("exporting", 2))
    )


_CpcBufferOperStatus_Type.__name__ = "Integer32"
_CpcBufferOperStatus_Object = MibTableColumn
cpcBufferOperStatus = _CpcBufferOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 3, 1, 1, 4),
    _CpcBufferOperStatus_Type()
)
cpcBufferOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpcBufferOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpcBufferOperStatus.setDescription("Operational status of a packet capture buffer. other : none of the following. exporting : buffer is being exported to the storage denoted by cpcSessionDestFileName from cpcSessionConfigEntry indexed by the same cpcSessionId.")
_CpcScheduleConfig_ObjectIdentity = ObjectIdentity
cpcScheduleConfig = _CpcScheduleConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 4)
)
_CpcScheduleConfigTable_Object = MibTable
cpcScheduleConfigTable = _CpcScheduleConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cpcScheduleConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cpcScheduleConfigTable.setDescription("A table of schedule configuration and information for packet capture sessions.")
_CpcScheduleConfigEntry_Object = MibTableRow
cpcScheduleConfigEntry = _CpcScheduleConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 4, 1, 1)
)
cpcScheduleConfigEntry.setIndexNames(
    (0, "CISCO-PACKET-CAPTURE-MIB", "cpcSessionId"),
)
if mibBuilder.loadTexts:
    cpcScheduleConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpcScheduleConfigEntry.setDescription("An entry containing schedule configuration and information for a packet capture session. An entry is created corresponding to each entry in cpcSessionConfigTable if scheduled operation is required for a packet capture session. This entry may not be modified if value of the corresponding instance of cpcSessionOperStatus is 'inProgress'.")
_CpcScheduleStartTime_Type = DateAndTime
_CpcScheduleStartTime_Object = MibTableColumn
cpcScheduleStartTime = _CpcScheduleStartTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 4, 1, 1, 1),
    _CpcScheduleStartTime_Type()
)
cpcScheduleStartTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpcScheduleStartTime.setStatus("current")
if mibBuilder.loadTexts:
    cpcScheduleStartTime.setDescription("The date and time this packet capture session will be started. A value of all zero with length of eight indicates either the scheduled time has expired or none is scheduled.")
_CpcScheduleCapturePeriod_Type = Unsigned32
_CpcScheduleCapturePeriod_Object = MibTableColumn
cpcScheduleCapturePeriod = _CpcScheduleCapturePeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 4, 1, 1, 2),
    _CpcScheduleCapturePeriod_Type()
)
cpcScheduleCapturePeriod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpcScheduleCapturePeriod.setStatus("current")
if mibBuilder.loadTexts:
    cpcScheduleCapturePeriod.setUnits("seconds")
if mibBuilder.loadTexts:
    cpcScheduleCapturePeriod.setDescription("The length of time, in seconds, that this packet capture session will be running. Value of zero indicates that there is no restriction on the capture period.")
_CpcSessionStats_ObjectIdentity = ObjectIdentity
cpcSessionStats = _CpcSessionStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 5)
)
_CpcSessionStatsTable_Object = MibTable
cpcSessionStatsTable = _CpcSessionStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cpcSessionStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cpcSessionStatsTable.setDescription("A table of statistic information for packet capture sessions.")
_CpcSessionStatsEntry_Object = MibTableRow
cpcSessionStatsEntry = _CpcSessionStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 5, 1, 1)
)
cpcSessionStatsEntry.setIndexNames(
    (0, "CISCO-PACKET-CAPTURE-MIB", "cpcSessionId"),
)
if mibBuilder.loadTexts:
    cpcSessionStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpcSessionStatsEntry.setDescription("An entry contains statistic information of a packet capture session.")
_CpcSessionPacketsReceived_Type = Unsigned32
_CpcSessionPacketsReceived_Object = MibTableColumn
cpcSessionPacketsReceived = _CpcSessionPacketsReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 5, 1, 1, 1),
    _CpcSessionPacketsReceived_Type()
)
cpcSessionPacketsReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpcSessionPacketsReceived.setStatus("current")
if mibBuilder.loadTexts:
    cpcSessionPacketsReceived.setDescription("Indicates the number of packets received in this sessions.")
_CpcSessionPacketsCaptured_Type = Unsigned32
_CpcSessionPacketsCaptured_Object = MibTableColumn
cpcSessionPacketsCaptured = _CpcSessionPacketsCaptured_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 5, 1, 1, 2),
    _CpcSessionPacketsCaptured_Type()
)
cpcSessionPacketsCaptured.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpcSessionPacketsCaptured.setStatus("current")
if mibBuilder.loadTexts:
    cpcSessionPacketsCaptured.setDescription("Indicates the number of packets captured in this session.")
_CpcSessionPacketsDropped_Type = Unsigned32
_CpcSessionPacketsDropped_Object = MibTableColumn
cpcSessionPacketsDropped = _CpcSessionPacketsDropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 1, 5, 1, 1, 3),
    _CpcSessionPacketsDropped_Type()
)
cpcSessionPacketsDropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpcSessionPacketsDropped.setStatus("current")
if mibBuilder.loadTexts:
    cpcSessionPacketsDropped.setDescription("Indicates the number of packets dropped in this session.")
_CpcMIBConformance_ObjectIdentity = ObjectIdentity
cpcMIBConformance = _CpcMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 2)
)
_CpcMIBCompliances_ObjectIdentity = ObjectIdentity
cpcMIBCompliances = _CpcMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 2, 1)
)
_CpcMIBGroups_ObjectIdentity = ObjectIdentity
cpcMIBGroups = _CpcMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 2, 2)
)

# Managed Objects groups

cpcGenericConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 2, 2, 1)
)
cpcGenericConfigGroup.setObjects(
      *(("CISCO-PACKET-CAPTURE-MIB", "cpcMaxSessionAllowed"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcSessionOperStatus"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcSessionMaxSources"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcSessionPacketLength"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcSessionPacketLimits"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcSessionAction"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcSessionConfigStatus"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcCaptureSourceIfDirection"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcCaptureSourceIfStatus"))
)
if mibBuilder.loadTexts:
    cpcGenericConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpcGenericConfigGroup.setDescription("A collection of object(s) that provides the generic configuration for packet capture feature.")

cpcFilterConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 2, 2, 2)
)
cpcFilterConfigGroup.setObjects(
    ("CISCO-PACKET-CAPTURE-MIB", "cpcMaxFilterAllowed")
)
if mibBuilder.loadTexts:
    cpcFilterConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpcFilterConfigGroup.setDescription("A collection of object(s) that provides general filter configuration for packet capture feature.")

cpcMacFilterConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 2, 2, 3)
)
cpcMacFilterConfigGroup.setObjects(
    ("CISCO-PACKET-CAPTURE-MIB", "cpcMacFilterRowStatus")
)
if mibBuilder.loadTexts:
    cpcMacFilterConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpcMacFilterConfigGroup.setDescription("A collection of object(s) that provides the MAC address filter configuration for packet capture feature.")

cpcIpFilterConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 2, 2, 4)
)
cpcIpFilterConfigGroup.setObjects(
      *(("CISCO-PACKET-CAPTURE-MIB", "cpcIpFilterMask"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcIpFilterRowStatus"))
)
if mibBuilder.loadTexts:
    cpcIpFilterConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpcIpFilterConfigGroup.setDescription("A collection of object(s) that provides the IP address filter configuration for packet capture feature.")

cpcDestFileNameConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 2, 2, 5)
)
cpcDestFileNameConfigGroup.setObjects(
    ("CISCO-PACKET-CAPTURE-MIB", "cpcSessionDestFileName")
)
if mibBuilder.loadTexts:
    cpcDestFileNameConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpcDestFileNameConfigGroup.setDescription("A collection of object(s) that provides configuration for destination file for packet capture feature.")

cpcPacketLengthFilterConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 2, 2, 6)
)
cpcPacketLengthFilterConfigGroup.setObjects(
      *(("CISCO-PACKET-CAPTURE-MIB", "cpcPacketLengthFilterMin"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcPacketLengthFilterMax"))
)
if mibBuilder.loadTexts:
    cpcPacketLengthFilterConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpcPacketLengthFilterConfigGroup.setDescription("A collection of object(s) that provides packet length filter configuration for packet capture feature.")

cpcEthertypeFilterConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 2, 2, 7)
)
cpcEthertypeFilterConfigGroup.setObjects(
      *(("CISCO-PACKET-CAPTURE-MIB", "cpcMaxEthertypeFilterAllowed"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcEthertypeFilterStatus"))
)
if mibBuilder.loadTexts:
    cpcEthertypeFilterConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpcEthertypeFilterConfigGroup.setDescription("A collection of object(s) that provides Ethertype filter configuration for packet capture feature.")

cpcVlanFilterConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 2, 2, 8)
)
cpcVlanFilterConfigGroup.setObjects(
      *(("CISCO-PACKET-CAPTURE-MIB", "cpcMaxVlanFilterAllowed"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcVlanFilterRowStatus"))
)
if mibBuilder.loadTexts:
    cpcVlanFilterConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpcVlanFilterConfigGroup.setDescription("A collection of object(s) that provides VLAN filter configuration for packet capture feature.")

cpcAccessGroupFilterConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 2, 2, 9)
)
cpcAccessGroupFilterConfigGroup.setObjects(
      *(("CISCO-PACKET-CAPTURE-MIB", "cpcMaxAccessGroupFilterAllowed"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcAccessGroupFilterStatus"))
)
if mibBuilder.loadTexts:
    cpcAccessGroupFilterConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpcAccessGroupFilterConfigGroup.setDescription("A collection of object(s) that provides Access Group filter configuration for packet capture feature.")

cpcBufferConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 2, 2, 10)
)
cpcBufferConfigGroup.setObjects(
      *(("CISCO-PACKET-CAPTURE-MIB", "cpcBufferType"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcBufferSize"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcBufferAction"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcBufferOperStatus"))
)
if mibBuilder.loadTexts:
    cpcBufferConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpcBufferConfigGroup.setDescription("A collection of object(s) that provides buffer configuration for packet capture feature.")

cpcScheduleConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 2, 2, 11)
)
cpcScheduleConfigGroup.setObjects(
      *(("CISCO-PACKET-CAPTURE-MIB", "cpcScheduleStartTime"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcScheduleCapturePeriod"))
)
if mibBuilder.loadTexts:
    cpcScheduleConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpcScheduleConfigGroup.setDescription("A collection of object(s) that provides schedule configuration for packet capture feature.")

cpcSessionStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 2, 2, 12)
)
cpcSessionStatsGroup.setObjects(
      *(("CISCO-PACKET-CAPTURE-MIB", "cpcSessionPacketsReceived"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcSessionPacketsCaptured"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcSessionPacketsDropped"))
)
if mibBuilder.loadTexts:
    cpcSessionStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpcSessionStatsGroup.setDescription("A collection of object(s) that provides statistic information for packet capture feature.")

cpcMaxMacFilterConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 2, 2, 13)
)
cpcMaxMacFilterConfigGroup.setObjects(
    ("CISCO-PACKET-CAPTURE-MIB", "cpcMaxMacFilterAllowed")
)
if mibBuilder.loadTexts:
    cpcMaxMacFilterConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpcMaxMacFilterConfigGroup.setDescription("A collection of object(s) that provides information on the maximum MAC address filter allowed for each packet capture session.")

cpcMaxIpFilterConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 2, 2, 14)
)
cpcMaxIpFilterConfigGroup.setObjects(
    ("CISCO-PACKET-CAPTURE-MIB", "cpcMaxIpFilterAllowed")
)
if mibBuilder.loadTexts:
    cpcMaxIpFilterConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpcMaxIpFilterConfigGroup.setDescription("A collection of object(s) that provides information on the maximum IP address filter allowed for each packet capture session.")

cpcSessionPacketRateLimitGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 2, 2, 15)
)
cpcSessionPacketRateLimitGroup.setObjects(
    ("CISCO-PACKET-CAPTURE-MIB", "cpcSessionPacketRateLimit")
)
if mibBuilder.loadTexts:
    cpcSessionPacketRateLimitGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpcSessionPacketRateLimitGroup.setDescription("A collection of object(s) that provides rate limit configuration for packet capture feature.")

cpcSessionDescrGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 2, 2, 16)
)
cpcSessionDescrGroup.setObjects(
    ("CISCO-PACKET-CAPTURE-MIB", "cpcSessionDescr")
)
if mibBuilder.loadTexts:
    cpcSessionDescrGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpcSessionDescrGroup.setDescription("A collection of object(s) that provides session description configuration for packet capture feature.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cpcCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 2, 1, 1)
)
cpcCompliance.setObjects(
      *(("CISCO-PACKET-CAPTURE-MIB", "cpcGenericConfigGroup"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcFilterConfigGroup"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcMacFilterConfigGroup"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcIpFilterConfigGroup"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcDestFileNameConfigGroup"))
)
if mibBuilder.loadTexts:
    cpcCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cpcCompliance.setDescription("The compliance statement for devices that implement CISCO-PACKET-CAPTURE-MIB.")

cpcComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 602, 2, 1, 2)
)
cpcComplianceRev1.setObjects(
      *(("CISCO-PACKET-CAPTURE-MIB", "cpcGenericConfigGroup"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcFilterConfigGroup"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcMacFilterConfigGroup"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcIpFilterConfigGroup"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcDestFileNameConfigGroup"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcPacketLengthFilterConfigGroup"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcEthertypeFilterConfigGroup"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcVlanFilterConfigGroup"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcAccessGroupFilterConfigGroup"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcBufferConfigGroup"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcScheduleConfigGroup"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcSessionStatsGroup"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcMaxMacFilterConfigGroup"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcMaxIpFilterConfigGroup"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcSessionPacketRateLimitGroup"),
        ("CISCO-PACKET-CAPTURE-MIB", "cpcSessionDescrGroup"))
)
if mibBuilder.loadTexts:
    cpcComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpcComplianceRev1.setDescription("The compliance statement for devices that implement CISCO-PACKET-CAPTURE-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-PACKET-CAPTURE-MIB",
    **{"CiscoPacketCaptureFilterCriteria": CiscoPacketCaptureFilterCriteria,
       "ciscoPacketCaptureMIB": ciscoPacketCaptureMIB,
       "cpcMIBNotification": cpcMIBNotification,
       "cpcMIBObjects": cpcMIBObjects,
       "cpcGenericConfig": cpcGenericConfig,
       "cpcMaxSessionAllowed": cpcMaxSessionAllowed,
       "cpcSessionConfigTable": cpcSessionConfigTable,
       "cpcSessionConfigEntry": cpcSessionConfigEntry,
       "cpcSessionId": cpcSessionId,
       "cpcSessionOperStatus": cpcSessionOperStatus,
       "cpcSessionDestFileName": cpcSessionDestFileName,
       "cpcSessionPacketLength": cpcSessionPacketLength,
       "cpcSessionPacketLimits": cpcSessionPacketLimits,
       "cpcSessionAction": cpcSessionAction,
       "cpcSessionConfigStatus": cpcSessionConfigStatus,
       "cpcSessionPacketRateLimit": cpcSessionPacketRateLimit,
       "cpcSessionDescr": cpcSessionDescr,
       "cpcSessionMaxSources": cpcSessionMaxSources,
       "cpcCaptureSourceIfTable": cpcCaptureSourceIfTable,
       "cpcCaptureSourceIfEntry": cpcCaptureSourceIfEntry,
       "cpcCaptureSourceIfDirection": cpcCaptureSourceIfDirection,
       "cpcCaptureSourceIfStatus": cpcCaptureSourceIfStatus,
       "cpcFilterConfig": cpcFilterConfig,
       "cpcMaxFilterAllowed": cpcMaxFilterAllowed,
       "cpcMacFilterTable": cpcMacFilterTable,
       "cpcMacFilterEntry": cpcMacFilterEntry,
       "cpcMacFilterMacAddress": cpcMacFilterMacAddress,
       "cpcMacFilterCriteria": cpcMacFilterCriteria,
       "cpcMacFilterRowStatus": cpcMacFilterRowStatus,
       "cpcIpFilterTable": cpcIpFilterTable,
       "cpcIpFilterEntry": cpcIpFilterEntry,
       "cpcIpFilterAddressType": cpcIpFilterAddressType,
       "cpcIpFilterAddress": cpcIpFilterAddress,
       "cpcIpFilterCriteria": cpcIpFilterCriteria,
       "cpcIpFilterMask": cpcIpFilterMask,
       "cpcIpFilterRowStatus": cpcIpFilterRowStatus,
       "cpcMaxMacFilterAllowed": cpcMaxMacFilterAllowed,
       "cpcMaxIpFilterAllowed": cpcMaxIpFilterAllowed,
       "cpcPacketLengthFilterTable": cpcPacketLengthFilterTable,
       "cpcPacketLengthFilterEntry": cpcPacketLengthFilterEntry,
       "cpcPacketLengthFilterMin": cpcPacketLengthFilterMin,
       "cpcPacketLengthFilterMax": cpcPacketLengthFilterMax,
       "cpcMaxEthertypeFilterAllowed": cpcMaxEthertypeFilterAllowed,
       "cpcEthertypeFilterTable": cpcEthertypeFilterTable,
       "cpcEthertypeFilterEntry": cpcEthertypeFilterEntry,
       "cpcEthertypeFilterValue": cpcEthertypeFilterValue,
       "cpcEthertypeFilterStatus": cpcEthertypeFilterStatus,
       "cpcMaxVlanFilterAllowed": cpcMaxVlanFilterAllowed,
       "cpcVlanFilterTable": cpcVlanFilterTable,
       "cpcVlanFilterEntry": cpcVlanFilterEntry,
       "cpcVlanFilterVlanIndex": cpcVlanFilterVlanIndex,
       "cpcVlanFilterRowStatus": cpcVlanFilterRowStatus,
       "cpcMaxAccessGroupFilterAllowed": cpcMaxAccessGroupFilterAllowed,
       "cpcAccessGroupFilterTable": cpcAccessGroupFilterTable,
       "cpcAccessGroupFilterEntry": cpcAccessGroupFilterEntry,
       "cpcAccessGroupFilterType": cpcAccessGroupFilterType,
       "cpcAccessGroupFilterName": cpcAccessGroupFilterName,
       "cpcAccessGroupFilterStatus": cpcAccessGroupFilterStatus,
       "cpcBufferConfig": cpcBufferConfig,
       "cpcBufferConfigTable": cpcBufferConfigTable,
       "cpcBufferConfigEntry": cpcBufferConfigEntry,
       "cpcBufferType": cpcBufferType,
       "cpcBufferSize": cpcBufferSize,
       "cpcBufferAction": cpcBufferAction,
       "cpcBufferOperStatus": cpcBufferOperStatus,
       "cpcScheduleConfig": cpcScheduleConfig,
       "cpcScheduleConfigTable": cpcScheduleConfigTable,
       "cpcScheduleConfigEntry": cpcScheduleConfigEntry,
       "cpcScheduleStartTime": cpcScheduleStartTime,
       "cpcScheduleCapturePeriod": cpcScheduleCapturePeriod,
       "cpcSessionStats": cpcSessionStats,
       "cpcSessionStatsTable": cpcSessionStatsTable,
       "cpcSessionStatsEntry": cpcSessionStatsEntry,
       "cpcSessionPacketsReceived": cpcSessionPacketsReceived,
       "cpcSessionPacketsCaptured": cpcSessionPacketsCaptured,
       "cpcSessionPacketsDropped": cpcSessionPacketsDropped,
       "cpcMIBConformance": cpcMIBConformance,
       "cpcMIBCompliances": cpcMIBCompliances,
       "cpcCompliance": cpcCompliance,
       "cpcComplianceRev1": cpcComplianceRev1,
       "cpcMIBGroups": cpcMIBGroups,
       "cpcGenericConfigGroup": cpcGenericConfigGroup,
       "cpcFilterConfigGroup": cpcFilterConfigGroup,
       "cpcMacFilterConfigGroup": cpcMacFilterConfigGroup,
       "cpcIpFilterConfigGroup": cpcIpFilterConfigGroup,
       "cpcDestFileNameConfigGroup": cpcDestFileNameConfigGroup,
       "cpcPacketLengthFilterConfigGroup": cpcPacketLengthFilterConfigGroup,
       "cpcEthertypeFilterConfigGroup": cpcEthertypeFilterConfigGroup,
       "cpcVlanFilterConfigGroup": cpcVlanFilterConfigGroup,
       "cpcAccessGroupFilterConfigGroup": cpcAccessGroupFilterConfigGroup,
       "cpcBufferConfigGroup": cpcBufferConfigGroup,
       "cpcScheduleConfigGroup": cpcScheduleConfigGroup,
       "cpcSessionStatsGroup": cpcSessionStatsGroup,
       "cpcMaxMacFilterConfigGroup": cpcMaxMacFilterConfigGroup,
       "cpcMaxIpFilterConfigGroup": cpcMaxIpFilterConfigGroup,
       "cpcSessionPacketRateLimitGroup": cpcSessionPacketRateLimitGroup,
       "cpcSessionDescrGroup": cpcSessionDescrGroup}
)
