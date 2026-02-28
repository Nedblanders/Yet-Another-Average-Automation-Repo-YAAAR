# SNMP MIB module (DSG-IF-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\DOCS-DSG-IF-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:25:41 2026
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

(clabProjDocsis,) = mibBuilder.importSymbols(
    "CLAB-DEF-MIB",
    "clabProjDocsis")

(InterfaceIndex,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "ifIndex")

(InetAddress,
 InetAddressPrefixLength,
 InetAddressType,
 InetPortNumber) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressPrefixLength",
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

dsgIfMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3)
)
if mibBuilder.loadTexts:
    dsgIfMIB.setRevisions(
        ("2004-08-04 00:00",)
    )
if mibBuilder.loadTexts:
    dsgIfMIB.setLastUpdated("200411240000Z")
if mibBuilder.loadTexts:
    dsgIfMIB.setOrganization("Cable Television Laboratories, Inc")
if mibBuilder.loadTexts:
    dsgIfMIB.setContactInfo("Postal: Cable Television Laboratories, Inc. 858 Coal Creek Circle Louisville, Colorado 80027 U.S.A. Phone : +1 303-661-9100 Fax : +1 303-661-9199 E-mail: ")
if mibBuilder.loadTexts:
    dsgIfMIB.setDescription("This is the MIB Module for the DOCSIS Set-top Gateway (DSG). The DSG provides a one-way IP datagram transport for Out-Of-Band (OOB) messaging to cable set-top clients. The one-way IP datagram transport is called a DSG Tunnel. A DSG Tunnel carrying either a broadcast, unicast or multicast IP datagram stream originating at the DOCSIS Set-top Gateway and carrying Out-Of-Band messages intended for set-top clients. It is carried over one or more downstream DOCSIS channels. Multiple DSG tunnels may exist on a single downstream DOCSIS channel.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_DsgIfMIBNotifications_ObjectIdentity = ObjectIdentity
dsgIfMIBNotifications = _DsgIfMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 0)
)
_DsgIfMIBObjects_ObjectIdentity = ObjectIdentity
dsgIfMIBObjects = _DsgIfMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1)
)
_DsgIfClassifier_ObjectIdentity = ObjectIdentity
dsgIfClassifier = _DsgIfClassifier_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 1)
)
_DsgIfClassifierTable_Object = MibTable
dsgIfClassifierTable = _DsgIfClassifierTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 1, 1)
)
if mibBuilder.loadTexts:
    dsgIfClassifierTable.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfClassifierTable.setDescription("The Classifier Table contains attributes use to classify inbound packets into the tunnel and classifiers for the DSG clients, encoding in the DCD messages on the downstream channels to which the classifiers apply.")
_DsgIfClassifierEntry_Object = MibTableRow
dsgIfClassifierEntry = _DsgIfClassifierEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 1, 1, 1)
)
dsgIfClassifierEntry.setIndexNames(
    (0, "DSG-IF-MIB", "dsgIfTunnelIndex"),
    (0, "DSG-IF-MIB", "dsgIfClassId"),
)
if mibBuilder.loadTexts:
    dsgIfClassifierEntry.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfClassifierEntry.setDescription("An entry in the Classifier Table. Rows are created by an SNMP SET request setting the value of dsgIfClassRowStatus to 'createAndGo'. Each entry is created for a tunnel, index by dsgTunnelIndex. Rows are deleted by an SNMP SET request setting the value of dsgIfClassRowStatus to 'destroy'.")


class _DsgIfClassId_Type(Unsigned32):
    """Custom type dsgIfClassId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_DsgIfClassId_Type.__name__ = "Unsigned32"
_DsgIfClassId_Object = MibTableColumn
dsgIfClassId = _DsgIfClassId_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 1, 1, 1, 1),
    _DsgIfClassId_Type()
)
dsgIfClassId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    dsgIfClassId.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfClassId.setDescription("The index that provides a unique classifier (in a DSG Agent). This value corresponds to the Classifier ID TLV in the DCD message.")


class _DsgIfClassPriority_Type(Unsigned32):
    """Custom type dsgIfClassPriority based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_DsgIfClassPriority_Type.__name__ = "Unsigned32"
_DsgIfClassPriority_Object = MibTableColumn
dsgIfClassPriority = _DsgIfClassPriority_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 1, 1, 1, 2),
    _DsgIfClassPriority_Type()
)
dsgIfClassPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dsgIfClassPriority.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfClassPriority.setDescription("The priority of this classifier. Default value 0 indicates lowest priority.")


class _DsgIfClassSrcIpAddrType_Type(InetAddressType):
    """Custom type dsgIfClassSrcIpAddrType based on InetAddressType"""
    defaultValue = 1


_DsgIfClassSrcIpAddrType_Type.__name__ = "InetAddressType"
_DsgIfClassSrcIpAddrType_Object = MibTableColumn
dsgIfClassSrcIpAddrType = _DsgIfClassSrcIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 1, 1, 1, 3),
    _DsgIfClassSrcIpAddrType_Type()
)
dsgIfClassSrcIpAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dsgIfClassSrcIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfClassSrcIpAddrType.setDescription("The type of internet address of dsgIfClassSrcIpAddress.")


class _DsgIfClassSrcIpAddr_Type(InetAddress):
    """Custom type dsgIfClassSrcIpAddr based on InetAddress"""
    defaultHexValue = "00000000"


_DsgIfClassSrcIpAddr_Type.__name__ = "InetAddress"
_DsgIfClassSrcIpAddr_Object = MibTableColumn
dsgIfClassSrcIpAddr = _DsgIfClassSrcIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 1, 1, 1, 4),
    _DsgIfClassSrcIpAddr_Type()
)
dsgIfClassSrcIpAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dsgIfClassSrcIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfClassSrcIpAddr.setDescription("The source IP address to be matched for this classifier. A value 0 for this object indicates a match of any IP address. A value that contains non-zero bits outside the range indicated by dsgIfClassSrcIpPrefixLength is invalid and should be rejected.")


class _DsgIfClassSrcIpPrefixLength_Type(InetAddressPrefixLength):
    """Custom type dsgIfClassSrcIpPrefixLength based on InetAddressPrefixLength"""
    defaultValue = 32


_DsgIfClassSrcIpPrefixLength_Type.__name__ = "InetAddressPrefixLength"
_DsgIfClassSrcIpPrefixLength_Object = MibTableColumn
dsgIfClassSrcIpPrefixLength = _DsgIfClassSrcIpPrefixLength_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 1, 1, 1, 5),
    _DsgIfClassSrcIpPrefixLength_Type()
)
dsgIfClassSrcIpPrefixLength.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dsgIfClassSrcIpPrefixLength.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfClassSrcIpPrefixLength.setDescription("The length of the CIDR Prefix carried in dsgIfClassSrcIpAddr. In IPv4 addresses, a length of 32 indicates a match of a single host address, and a length between 0 and 32 indicates the use of a CIDR Prefix. A length of 0 is not allowed. This object is irrelevant and not used when dsgIfClassSrcIpAddr value is 0.")


class _DsgIfClassDestIpAddressType_Type(InetAddressType):
    """Custom type dsgIfClassDestIpAddressType based on InetAddressType"""
    defaultValue = 1


_DsgIfClassDestIpAddressType_Type.__name__ = "InetAddressType"
_DsgIfClassDestIpAddressType_Object = MibTableColumn
dsgIfClassDestIpAddressType = _DsgIfClassDestIpAddressType_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 1, 1, 1, 6),
    _DsgIfClassDestIpAddressType_Type()
)
dsgIfClassDestIpAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dsgIfClassDestIpAddressType.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfClassDestIpAddressType.setDescription("The type of internet address of dsgIfClassDestIpAddress.")


class _DsgIfClassDestIpAddress_Type(InetAddress):
    """Custom type dsgIfClassDestIpAddress based on InetAddress"""
    defaultHexValue = "00000000"


_DsgIfClassDestIpAddress_Type.__name__ = "InetAddress"
_DsgIfClassDestIpAddress_Object = MibTableColumn
dsgIfClassDestIpAddress = _DsgIfClassDestIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 1, 1, 1, 7),
    _DsgIfClassDestIpAddress_Type()
)
dsgIfClassDestIpAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dsgIfClassDestIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfClassDestIpAddress.setDescription("The destination IP address to be matched for this classifier.")


class _DsgIfClassDestPortStart_Type(InetPortNumber):
    """Custom type dsgIfClassDestPortStart based on InetPortNumber"""
    defaultValue = 0


_DsgIfClassDestPortStart_Type.__name__ = "InetPortNumber"
_DsgIfClassDestPortStart_Object = MibTableColumn
dsgIfClassDestPortStart = _DsgIfClassDestPortStart_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 1, 1, 1, 8),
    _DsgIfClassDestPortStart_Type()
)
dsgIfClassDestPortStart.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dsgIfClassDestPortStart.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfClassDestPortStart.setDescription("This is the inclusive lower bound of the transport-layer source port range that is to be matched.")


class _DsgIfClassDestPortEnd_Type(InetPortNumber):
    """Custom type dsgIfClassDestPortEnd based on InetPortNumber"""
    defaultValue = 65535


_DsgIfClassDestPortEnd_Type.__name__ = "InetPortNumber"
_DsgIfClassDestPortEnd_Object = MibTableColumn
dsgIfClassDestPortEnd = _DsgIfClassDestPortEnd_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 1, 1, 1, 9),
    _DsgIfClassDestPortEnd_Type()
)
dsgIfClassDestPortEnd.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dsgIfClassDestPortEnd.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfClassDestPortEnd.setDescription("This is the inclusive higher bound of the transport-layer source port range that is to be matched.")
_DsgIfClassRowStatus_Type = RowStatus
_DsgIfClassRowStatus_Object = MibTableColumn
dsgIfClassRowStatus = _DsgIfClassRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 1, 1, 1, 10),
    _DsgIfClassRowStatus_Type()
)
dsgIfClassRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dsgIfClassRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfClassRowStatus.setDescription("The status of the row. A value of active(1) indicates that this classifier is applied to this tunnel. A value of notInService(2) indicates that matching of the packets are ignored and this classifier parameters will not be included in the DCD message.")


class _DsgIfClassIncludeInDCD_Type(TruthValue):
    """Custom type dsgIfClassIncludeInDCD based on TruthValue"""
    defaultValue = 2


_DsgIfClassIncludeInDCD_Type.__name__ = "TruthValue"
_DsgIfClassIncludeInDCD_Object = MibTableColumn
dsgIfClassIncludeInDCD = _DsgIfClassIncludeInDCD_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 1, 1, 1, 11),
    _DsgIfClassIncludeInDCD_Type()
)
dsgIfClassIncludeInDCD.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dsgIfClassIncludeInDCD.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfClassIncludeInDCD.setDescription("Indicates whether or not this DSG Classifier will be sent in DCD messages for use as a Layer-3 and Layer-4 packet filter by the DSG eCM.")
_DsgIfTunnel_ObjectIdentity = ObjectIdentity
dsgIfTunnel = _DsgIfTunnel_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 2)
)
_DsgIfTunnelTable_Object = MibTable
dsgIfTunnelTable = _DsgIfTunnelTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 2, 1)
)
if mibBuilder.loadTexts:
    dsgIfTunnelTable.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfTunnelTable.setDescription("The DSG Tunnel Table contains group(s) of tunnel(s). Each tunnel is associated to the destination MAC address.")
_DsgIfTunnelEntry_Object = MibTableRow
dsgIfTunnelEntry = _DsgIfTunnelEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 2, 1, 1)
)
dsgIfTunnelEntry.setIndexNames(
    (0, "DSG-IF-MIB", "dsgIfTunnelIndex"),
)
if mibBuilder.loadTexts:
    dsgIfTunnelEntry.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfTunnelEntry.setDescription("An entry in the DSG Tunnel Table. Rows are created by an SNMP SET request setting the value of dsgIfTunnelRowStatus to 'createAndGo'. Each entry associated to a tunnel. A dsgIfTunnelGroupIndex represents a group of tunnels that could be associated to one or more downstream. Each dsgIfTunnelIndex represents a tunnel. Rows are deleted by an SNMP SET request setting the value of dsgIfTunnelRowStatus to 'destroy'.")
_DsgIfTunnelIndex_Type = Unsigned32
_DsgIfTunnelIndex_Object = MibTableColumn
dsgIfTunnelIndex = _DsgIfTunnelIndex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 2, 1, 1, 1),
    _DsgIfTunnelIndex_Type()
)
dsgIfTunnelIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    dsgIfTunnelIndex.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfTunnelIndex.setDescription("The index into the DSG Tunnel table that represent a tunnel.")
_DsgIfTunnelGroupIndex_Type = Unsigned32
_DsgIfTunnelGroupIndex_Object = MibTableColumn
dsgIfTunnelGroupIndex = _DsgIfTunnelGroupIndex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 2, 1, 1, 2),
    _DsgIfTunnelGroupIndex_Type()
)
dsgIfTunnelGroupIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dsgIfTunnelGroupIndex.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfTunnelGroupIndex.setDescription("This index represents a group of tunnels that could be associated to one or more downstream which mapped to dsgIfTunnelGrpIndex.")
_DsgIfTunnelClientIdListIndex_Type = Unsigned32
_DsgIfTunnelClientIdListIndex_Object = MibTableColumn
dsgIfTunnelClientIdListIndex = _DsgIfTunnelClientIdListIndex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 2, 1, 1, 3),
    _DsgIfTunnelClientIdListIndex_Type()
)
dsgIfTunnelClientIdListIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dsgIfTunnelClientIdListIndex.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfTunnelClientIdListIndex.setDescription("This index represents a group of client id(s) which mapped to dsgIfClientIdListIndex.")


class _DsgIfTunnelMacAddress_Type(MacAddress):
    """Custom type dsgIfTunnelMacAddress based on MacAddress"""
    defaultHexValue = "000000000000"


_DsgIfTunnelMacAddress_Type.__name__ = "MacAddress"
_DsgIfTunnelMacAddress_Object = MibTableColumn
dsgIfTunnelMacAddress = _DsgIfTunnelMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 2, 1, 1, 4),
    _DsgIfTunnelMacAddress_Type()
)
dsgIfTunnelMacAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dsgIfTunnelMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfTunnelMacAddress.setDescription("The DSG tunnel destination MAC address.")
_DsgIfTunnelServiceClassName_Type = SnmpAdminString
_DsgIfTunnelServiceClassName_Object = MibTableColumn
dsgIfTunnelServiceClassName = _DsgIfTunnelServiceClassName_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 2, 1, 1, 5),
    _DsgIfTunnelServiceClassName_Type()
)
dsgIfTunnelServiceClassName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dsgIfTunnelServiceClassName.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfTunnelServiceClassName.setReference("SP-RFIv1.1-I10-030730, Appendix C.2.2.3.4")
if mibBuilder.loadTexts:
    dsgIfTunnelServiceClassName.setDescription("The Service Class Name that associated to the docsQosServiceClassName(in DOCS-QOS-MIB). Creation of a Service Class MUST be configured through the docsQosServiceClassTable. Only partial of the docsQosServiceClassTable objects are applicable to the DSG service class thus some are ignored. If the referenced parameter is not present in the corresponding DOCSIS QOS Parameter Set, the default value of this object is a zero length string.")
_DsgIfTunnelRowStatus_Type = RowStatus
_DsgIfTunnelRowStatus_Object = MibTableColumn
dsgIfTunnelRowStatus = _DsgIfTunnelRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 2, 1, 1, 6),
    _DsgIfTunnelRowStatus_Type()
)
dsgIfTunnelRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dsgIfTunnelRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfTunnelRowStatus.setDescription("The status of the row. A value of notInService(2) indicates that this tunnel is disabled and no OOB traffic will be forwarded to DSG clients and this tunnel parameters will not be included in the DCD message.")
_DsgIfTunnelGrpToChannel_ObjectIdentity = ObjectIdentity
dsgIfTunnelGrpToChannel = _DsgIfTunnelGrpToChannel_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 3)
)
_DsgIfTunnelGrpToChannelTable_Object = MibTable
dsgIfTunnelGrpToChannelTable = _DsgIfTunnelGrpToChannelTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 3, 1)
)
if mibBuilder.loadTexts:
    dsgIfTunnelGrpToChannelTable.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfTunnelGrpToChannelTable.setDescription("The DSG Tunnel Group to Channel Table associates a group of tunnels to one or more downstream channel.")
_DsgIfTunnelGrpToChannelEntry_Object = MibTableRow
dsgIfTunnelGrpToChannelEntry = _DsgIfTunnelGrpToChannelEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 3, 1, 1)
)
dsgIfTunnelGrpToChannelEntry.setIndexNames(
    (0, "DSG-IF-MIB", "dsgIfTunnelGrpIndex"),
    (0, "DSG-IF-MIB", "dsgIfTunnelGrpChannelIndex"),
)
if mibBuilder.loadTexts:
    dsgIfTunnelGrpToChannelEntry.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfTunnelGrpToChannelEntry.setDescription("An entry in the DSG Tunnel Table. Rows are created by an SNMP SET request setting the value of dsgIfTunnelGrpRowStatus to 'createAndGo'. Rows are deleted by an SNMP SET request setting the value of dsgIfTunnelRowStatus to 'destroy'.")
_DsgIfTunnelGrpIndex_Type = Unsigned32
_DsgIfTunnelGrpIndex_Object = MibTableColumn
dsgIfTunnelGrpIndex = _DsgIfTunnelGrpIndex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 3, 1, 1, 1),
    _DsgIfTunnelGrpIndex_Type()
)
dsgIfTunnelGrpIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    dsgIfTunnelGrpIndex.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfTunnelGrpIndex.setDescription("The index into this table.")
_DsgIfTunnelGrpChannelIndex_Type = Unsigned32
_DsgIfTunnelGrpChannelIndex_Object = MibTableColumn
dsgIfTunnelGrpChannelIndex = _DsgIfTunnelGrpChannelIndex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 3, 1, 1, 2),
    _DsgIfTunnelGrpChannelIndex_Type()
)
dsgIfTunnelGrpChannelIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    dsgIfTunnelGrpChannelIndex.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfTunnelGrpChannelIndex.setDescription("The index into this table.")
_DsgIfTunnelGrpDsIfIndex_Type = InterfaceIndex
_DsgIfTunnelGrpDsIfIndex_Object = MibTableColumn
dsgIfTunnelGrpDsIfIndex = _DsgIfTunnelGrpDsIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 3, 1, 1, 3),
    _DsgIfTunnelGrpDsIfIndex_Type()
)
dsgIfTunnelGrpDsIfIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dsgIfTunnelGrpDsIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfTunnelGrpDsIfIndex.setDescription("The downstream ifIndex that will be associated to this group of tunnel(s).")


class _DsgIfTunnelGrpRulePriority_Type(Unsigned32):
    """Custom type dsgIfTunnelGrpRulePriority based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_DsgIfTunnelGrpRulePriority_Type.__name__ = "Unsigned32"
_DsgIfTunnelGrpRulePriority_Object = MibTableColumn
dsgIfTunnelGrpRulePriority = _DsgIfTunnelGrpRulePriority_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 3, 1, 1, 4),
    _DsgIfTunnelGrpRulePriority_Type()
)
dsgIfTunnelGrpRulePriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dsgIfTunnelGrpRulePriority.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfTunnelGrpRulePriority.setDescription("The DSG rule priority determines the order of which channel and its associated UCIDs should be applied by the DSG client. The default value is 0, which is the lowest priority.")


class _DsgIfTunnelGrpUcidList_Type(OctetString):
    """Custom type dsgIfTunnelGrpUcidList based on OctetString"""
    defaultValue = OctetString("")

    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_DsgIfTunnelGrpUcidList_Type.__name__ = "OctetString"
_DsgIfTunnelGrpUcidList_Object = MibTableColumn
dsgIfTunnelGrpUcidList = _DsgIfTunnelGrpUcidList_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 3, 1, 1, 5),
    _DsgIfTunnelGrpUcidList_Type()
)
dsgIfTunnelGrpUcidList.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dsgIfTunnelGrpUcidList.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfTunnelGrpUcidList.setDescription("The list of Upstream Channel ID (UCID) values (octets) for which the DSG rule applies. A DSG client matches this parameter if its UCID value is included in the list. The default value of zero length string indicates that this DSG Rule applies to all DSG clients.")


class _DsgIfTunnelGrpVendorParamId_Type(Unsigned32):
    """Custom type dsgIfTunnelGrpVendorParamId based on Unsigned32"""
    defaultValue = 0


_DsgIfTunnelGrpVendorParamId_Type.__name__ = "Unsigned32"
_DsgIfTunnelGrpVendorParamId_Object = MibTableColumn
dsgIfTunnelGrpVendorParamId = _DsgIfTunnelGrpVendorParamId_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 3, 1, 1, 6),
    _DsgIfTunnelGrpVendorParamId_Type()
)
dsgIfTunnelGrpVendorParamId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dsgIfTunnelGrpVendorParamId.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfTunnelGrpVendorParamId.setDescription("The index of vendor parameter, dsgIfVendorParamId in the dsgIfVendorParamTable describing the vendor specific DSG parameters. If no associated entry in dsgIfVendorParamTable exists, this value is 0.")
_DsgIfTunnelGrpRowStatus_Type = RowStatus
_DsgIfTunnelGrpRowStatus_Object = MibTableColumn
dsgIfTunnelGrpRowStatus = _DsgIfTunnelGrpRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 3, 1, 1, 7),
    _DsgIfTunnelGrpRowStatus_Type()
)
dsgIfTunnelGrpRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dsgIfTunnelGrpRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfTunnelGrpRowStatus.setDescription("The status of this row. The value of notInService(2) indicates that this tunnel group is disabled and no OOB traffic on all the associated tunnel(s) will be forwarded to DSG clients and all parameters will not be included in the DCD message.")
_DsgIfDownstreamChannel_ObjectIdentity = ObjectIdentity
dsgIfDownstreamChannel = _DsgIfDownstreamChannel_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 4)
)
_DsgIfDownstreamTable_Object = MibTable
dsgIfDownstreamTable = _DsgIfDownstreamTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 4, 1)
)
if mibBuilder.loadTexts:
    dsgIfDownstreamTable.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfDownstreamTable.setDescription("The DSG Downstream Table contains the associated timers, vendor specific parameters index and the channel list index to a specific downstream.")
_DsgIfDownstreamEntry_Object = MibTableRow
dsgIfDownstreamEntry = _DsgIfDownstreamEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 4, 1, 1)
)
dsgIfDownstreamEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    dsgIfDownstreamEntry.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfDownstreamEntry.setDescription("An entry in the DSG Downstream Table. An entry in this table exists for each ifEntry with an ifType of docsCableDownstream(128).")


class _DsgIfDownTimerIndex_Type(Unsigned32):
    """Custom type dsgIfDownTimerIndex based on Unsigned32"""
    defaultValue = 0


_DsgIfDownTimerIndex_Type.__name__ = "Unsigned32"
_DsgIfDownTimerIndex_Object = MibTableColumn
dsgIfDownTimerIndex = _DsgIfDownTimerIndex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 4, 1, 1, 1),
    _DsgIfDownTimerIndex_Type()
)
dsgIfDownTimerIndex.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsgIfDownTimerIndex.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfDownTimerIndex.setDescription("The index into the timer table, dsgIfTimerTable providing the timers used by the DSG client(s). The default value 0 indicates there is no associated timers that need to be sent in the DCD message.")


class _DsgIfDownVendorParamId_Type(Unsigned32):
    """Custom type dsgIfDownVendorParamId based on Unsigned32"""
    defaultValue = 0


_DsgIfDownVendorParamId_Type.__name__ = "Unsigned32"
_DsgIfDownVendorParamId_Object = MibTableColumn
dsgIfDownVendorParamId = _DsgIfDownVendorParamId_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 4, 1, 1, 2),
    _DsgIfDownVendorParamId_Type()
)
dsgIfDownVendorParamId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsgIfDownVendorParamId.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfDownVendorParamId.setDescription("The index of vendor parameter, dsgIfVendorParamId in the dsgIfVendorParamTable describing the vendor specific DSG parameters. If no associated entry in dsgIfVendorParamTable exists, this value is 0.")


class _DsgIfDownChannelListIndex_Type(Unsigned32):
    """Custom type dsgIfDownChannelListIndex based on Unsigned32"""
    defaultValue = 0


_DsgIfDownChannelListIndex_Type.__name__ = "Unsigned32"
_DsgIfDownChannelListIndex_Object = MibTableColumn
dsgIfDownChannelListIndex = _DsgIfDownChannelListIndex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 4, 1, 1, 3),
    _DsgIfDownChannelListIndex_Type()
)
dsgIfDownChannelListIndex.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsgIfDownChannelListIndex.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfDownChannelListIndex.setDescription("The index of a the downstream frequency channel lists, dsgIfChannelListIndex in the dsgIfChannelListTable providing the list of downstream frequencies that contain DSG tunnels.")
_DsgIfDownEnableDCD_Type = TruthValue
_DsgIfDownEnableDCD_Object = MibTableColumn
dsgIfDownEnableDCD = _DsgIfDownEnableDCD_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 4, 1, 1, 4),
    _DsgIfDownEnableDCD_Type()
)
dsgIfDownEnableDCD.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsgIfDownEnableDCD.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfDownEnableDCD.setDescription("Used to enable or disable DCD messages to be sent on this downstream channel. The value is always true(1) for those downstreams that contains one or many DSG Tunnels.")
_DsgIfDCD_ObjectIdentity = ObjectIdentity
dsgIfDCD = _DsgIfDCD_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 5)
)
_DsgIfClientIdTable_Object = MibTable
dsgIfClientIdTable = _DsgIfClientIdTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 5, 1)
)
if mibBuilder.loadTexts:
    dsgIfClientIdTable.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfClientIdTable.setDescription("The Client Identification Table contains the client identification type and value. It also contains the vendor specific parameter identification. There could be multiple client ids associated to a tunnel, grouped by the dsgIfClientIdListIndex.")
_DsgIfClientIdEntry_Object = MibTableRow
dsgIfClientIdEntry = _DsgIfClientIdEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 5, 1, 1)
)
dsgIfClientIdEntry.setIndexNames(
    (0, "DSG-IF-MIB", "dsgIfClientIdListIndex"),
    (0, "DSG-IF-MIB", "dsgIfClientIdIndex"),
)
if mibBuilder.loadTexts:
    dsgIfClientIdEntry.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfClientIdEntry.setDescription("An entry in the Client Id Table. Rows are created by an SNMP SET request setting the value of dsgIfClientRowStatus to 'createAndGo'. Rows are deleted by an SNMP SET request setting the value of dsgIfClientIdRowStatus to 'destroy'.")
_DsgIfClientIdListIndex_Type = Unsigned32
_DsgIfClientIdListIndex_Object = MibTableColumn
dsgIfClientIdListIndex = _DsgIfClientIdListIndex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 5, 1, 1, 1),
    _DsgIfClientIdListIndex_Type()
)
dsgIfClientIdListIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    dsgIfClientIdListIndex.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfClientIdListIndex.setDescription("The index to this table.")
_DsgIfClientIdIndex_Type = Unsigned32
_DsgIfClientIdIndex_Object = MibTableColumn
dsgIfClientIdIndex = _DsgIfClientIdIndex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 5, 1, 1, 2),
    _DsgIfClientIdIndex_Type()
)
dsgIfClientIdIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    dsgIfClientIdIndex.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfClientIdIndex.setDescription("The index to each entry of the Client Id.")


class _DsgIfClientIdType_Type(Integer32):
    """Custom type dsgIfClientIdType based on Integer32"""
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
        *(("broadcast", 1),
          ("macAddress", 2),
          ("caSystemId", 3),
          ("applicationId", 4))
    )


_DsgIfClientIdType_Type.__name__ = "Integer32"
_DsgIfClientIdType_Object = MibTableColumn
dsgIfClientIdType = _DsgIfClientIdType_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 5, 1, 1, 3),
    _DsgIfClientIdType_Type()
)
dsgIfClientIdType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dsgIfClientIdType.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfClientIdType.setDescription("The Client Identification type. A DSG client id of type broadcast(1) received by all DSG client(s). A DSG client id of type macAddress(2) is received by the DSG client that has been assigned with this MAC address where the first 3 bytes is the Organization Unique Identifier (OUI). A DSG client id of type caSystemId(3) is received by the DSG client that has been assigned a CA_system_ID. A DSG client id of type applicationId(4) is received by the DSG client that has been assigned an application ID.")


class _DsgIfClientIdValue_Type(OctetString):
    """Custom type dsgIfClientIdValue based on OctetString"""
    defaultHexValue = "000000000000"

    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(6, 6),
    )
    fixed_length = 6


_DsgIfClientIdValue_Type.__name__ = "OctetString"
_DsgIfClientIdValue_Object = MibTableColumn
dsgIfClientIdValue = _DsgIfClientIdValue_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 5, 1, 1, 4),
    _DsgIfClientIdValue_Type()
)
dsgIfClientIdValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dsgIfClientIdValue.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfClientIdValue.setDescription("The Client Identification Value. The content depends on the value of the dsgIfClientIdType. The dsgIfClientIdType of a type broadcast(1), the value is empty string. The type of macAddress(2), the value represents the well known MAC address. The type of caSystemId(3) the value represents the CA System Id. The type of applicationId(4) the value represents the application Id.")


class _DsgIfClientVendorParamId_Type(Unsigned32):
    """Custom type dsgIfClientVendorParamId based on Unsigned32"""
    defaultValue = 0


_DsgIfClientVendorParamId_Type.__name__ = "Unsigned32"
_DsgIfClientVendorParamId_Object = MibTableColumn
dsgIfClientVendorParamId = _DsgIfClientVendorParamId_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 5, 1, 1, 5),
    _DsgIfClientVendorParamId_Type()
)
dsgIfClientVendorParamId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dsgIfClientVendorParamId.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfClientVendorParamId.setDescription("The index of the vendor parameter id, dsgIfVendorParamId in the dsgIfVendorParamTable describing the vendor specific DSG parameters. If no associated entry in dsgIfVendorParamTable exists, this value is 0.")
_DsgIfClientRowStatus_Type = RowStatus
_DsgIfClientRowStatus_Object = MibTableColumn
dsgIfClientRowStatus = _DsgIfClientRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 5, 1, 1, 6),
    _DsgIfClientRowStatus_Type()
)
dsgIfClientRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dsgIfClientRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfClientRowStatus.setDescription("The status of the row.")
_DsgIfVendorParamTable_Object = MibTable
dsgIfVendorParamTable = _DsgIfVendorParamTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 5, 2)
)
if mibBuilder.loadTexts:
    dsgIfVendorParamTable.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfVendorParamTable.setDescription("The DSG Vendor Parameter Table allows vendors to send specific parameters to the DSG clients within a DSG rule or within the DSG Configuration block in a DCD message.")
_DsgIfVendorParamEntry_Object = MibTableRow
dsgIfVendorParamEntry = _DsgIfVendorParamEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 5, 2, 1)
)
dsgIfVendorParamEntry.setIndexNames(
    (0, "DSG-IF-MIB", "dsgIfVendorParamId"),
    (0, "DSG-IF-MIB", "dsgIfVendorIndex"),
)
if mibBuilder.loadTexts:
    dsgIfVendorParamEntry.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfVendorParamEntry.setDescription("An entry in the DSG Vendor Parameter Table. Rows are created by an SNMP SET request setting the value of dsgIfVendorRowStatus to 'createAndGo'. Each entry represents one or more vendors specific parameters. Rows are deleted by an SNMP SET request setting the value of dsgIfVendorRowStatus to 'destroy'. There are limits to the amount of vendor specific information that can be carried in a DSG Rule or DSG Configuration block. An SNMP SET request which would result in these limits being exceeded should be rejected.")
_DsgIfVendorParamId_Type = Unsigned32
_DsgIfVendorParamId_Object = MibTableColumn
dsgIfVendorParamId = _DsgIfVendorParamId_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 5, 2, 1, 1),
    _DsgIfVendorParamId_Type()
)
dsgIfVendorParamId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    dsgIfVendorParamId.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfVendorParamId.setDescription("The index of the table.")
_DsgIfVendorIndex_Type = Unsigned32
_DsgIfVendorIndex_Object = MibTableColumn
dsgIfVendorIndex = _DsgIfVendorIndex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 5, 2, 1, 2),
    _DsgIfVendorIndex_Type()
)
dsgIfVendorIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    dsgIfVendorIndex.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfVendorIndex.setDescription("The Vendor Specific Index.")


class _DsgIfVendorOUI_Type(OctetString):
    """Custom type dsgIfVendorOUI based on OctetString"""
    defaultHexValue = "000000"

    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(3, 3),
    )
    fixed_length = 3


_DsgIfVendorOUI_Type.__name__ = "OctetString"
_DsgIfVendorOUI_Object = MibTableColumn
dsgIfVendorOUI = _DsgIfVendorOUI_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 5, 2, 1, 3),
    _DsgIfVendorOUI_Type()
)
dsgIfVendorOUI.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dsgIfVendorOUI.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfVendorOUI.setDescription("The Vendor assigned Organization Unique Id (OUI).")


class _DsgIfVendorValue_Type(OctetString):
    """Custom type dsgIfVendorValue based on OctetString"""
    defaultValue = OctetString("")

    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 50),
    )


_DsgIfVendorValue_Type.__name__ = "OctetString"
_DsgIfVendorValue_Object = MibTableColumn
dsgIfVendorValue = _DsgIfVendorValue_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 5, 2, 1, 4),
    _DsgIfVendorValue_Type()
)
dsgIfVendorValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dsgIfVendorValue.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfVendorValue.setDescription("The Vendor Specific Parameter Value.")
_DsgIfVendorRowStatus_Type = RowStatus
_DsgIfVendorRowStatus_Object = MibTableColumn
dsgIfVendorRowStatus = _DsgIfVendorRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 5, 2, 1, 5),
    _DsgIfVendorRowStatus_Type()
)
dsgIfVendorRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dsgIfVendorRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfVendorRowStatus.setDescription("The status of the row.")
_DsgIfChannelListTable_Object = MibTable
dsgIfChannelListTable = _DsgIfChannelListTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 5, 3)
)
if mibBuilder.loadTexts:
    dsgIfChannelListTable.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfChannelListTable.setDescription("The DSG Channel List Table contains list of one or multiple downstream frequencies that are carrying DSG tunnel(s).")
_DsgIfChannelListEntry_Object = MibTableRow
dsgIfChannelListEntry = _DsgIfChannelListEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 5, 3, 1)
)
dsgIfChannelListEntry.setIndexNames(
    (0, "DSG-IF-MIB", "dsgIfChannelListIndex"),
    (0, "DSG-IF-MIB", "dsgIfChannelIndex"),
)
if mibBuilder.loadTexts:
    dsgIfChannelListEntry.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfChannelListEntry.setDescription("An entry in the DSG Channel List Table. Rows are created by an SNMP SET request setting the value of dsgIfChannelRowStatus to 'createAndGo'. Rows are deleted by an SNMP SET request setting the value of dsgIfChannelRowStatus to 'destroy'.")
_DsgIfChannelListIndex_Type = Unsigned32
_DsgIfChannelListIndex_Object = MibTableColumn
dsgIfChannelListIndex = _DsgIfChannelListIndex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 5, 3, 1, 1),
    _DsgIfChannelListIndex_Type()
)
dsgIfChannelListIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    dsgIfChannelListIndex.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfChannelListIndex.setDescription("The index to this table.")
_DsgIfChannelIndex_Type = Unsigned32
_DsgIfChannelIndex_Object = MibTableColumn
dsgIfChannelIndex = _DsgIfChannelIndex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 5, 3, 1, 2),
    _DsgIfChannelIndex_Type()
)
dsgIfChannelIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    dsgIfChannelIndex.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfChannelIndex.setDescription("The index for each downstream frequency that contains the DSG tunnel(s).")


class _DsgIfChannelDsFreq_Type(Integer32):
    """Custom type dsgIfChannelDsFreq based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000000000),
    )


_DsgIfChannelDsFreq_Type.__name__ = "Integer32"
_DsgIfChannelDsFreq_Object = MibTableColumn
dsgIfChannelDsFreq = _DsgIfChannelDsFreq_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 5, 3, 1, 3),
    _DsgIfChannelDsFreq_Type()
)
dsgIfChannelDsFreq.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dsgIfChannelDsFreq.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfChannelDsFreq.setUnits("hertz")
if mibBuilder.loadTexts:
    dsgIfChannelDsFreq.setDescription("The DOCSIS downstream center frequency. The receive frequency MUST be a multiple of 62500Hz.")
_DsgIfChannelRowStatus_Type = RowStatus
_DsgIfChannelRowStatus_Object = MibTableColumn
dsgIfChannelRowStatus = _DsgIfChannelRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 5, 3, 1, 4),
    _DsgIfChannelRowStatus_Type()
)
dsgIfChannelRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dsgIfChannelRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfChannelRowStatus.setDescription("The status of the row.")
_DsgIfTimerTable_Object = MibTable
dsgIfTimerTable = _DsgIfTimerTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 5, 4)
)
if mibBuilder.loadTexts:
    dsgIfTimerTable.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfTimerTable.setDescription("The DSG Timer Table contains timers that are sent to the DSG client(s) via the DCD message.")
_DsgIfTimerEntry_Object = MibTableRow
dsgIfTimerEntry = _DsgIfTimerEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 5, 4, 1)
)
dsgIfTimerEntry.setIndexNames(
    (0, "DSG-IF-MIB", "dsgIfTimerIndex"),
)
if mibBuilder.loadTexts:
    dsgIfTimerEntry.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfTimerEntry.setDescription("An entry in the DSG Timer Table. Rows are created by an SNMP SET request setting the value of dsgIfTimerRowStatus to 'createAndGo'. Rows are deleted by an SNMP SET request setting the value of dsgIfTimerRowStatus to 'destroy'.")
_DsgIfTimerIndex_Type = Unsigned32
_DsgIfTimerIndex_Object = MibTableColumn
dsgIfTimerIndex = _DsgIfTimerIndex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 5, 4, 1, 1),
    _DsgIfTimerIndex_Type()
)
dsgIfTimerIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    dsgIfTimerIndex.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfTimerIndex.setDescription("The index to this table.")


class _DsgIfTimerTdsg1_Type(Unsigned32):
    """Custom type dsgIfTimerTdsg1 based on Unsigned32"""
    defaultValue = 2

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_DsgIfTimerTdsg1_Type.__name__ = "Unsigned32"
_DsgIfTimerTdsg1_Object = MibTableColumn
dsgIfTimerTdsg1 = _DsgIfTimerTdsg1_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 5, 4, 1, 2),
    _DsgIfTimerTdsg1_Type()
)
dsgIfTimerTdsg1.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dsgIfTimerTdsg1.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfTimerTdsg1.setUnits("second")
if mibBuilder.loadTexts:
    dsgIfTimerTdsg1.setDescription("Initialization Timeout. This is the timeout period for the DSG packets during initialization of the DSG client. The default value is 2 seconds.")


class _DsgIfTimerTdsg2_Type(Unsigned32):
    """Custom type dsgIfTimerTdsg2 based on Unsigned32"""
    defaultValue = 600

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_DsgIfTimerTdsg2_Type.__name__ = "Unsigned32"
_DsgIfTimerTdsg2_Object = MibTableColumn
dsgIfTimerTdsg2 = _DsgIfTimerTdsg2_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 5, 4, 1, 3),
    _DsgIfTimerTdsg2_Type()
)
dsgIfTimerTdsg2.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dsgIfTimerTdsg2.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfTimerTdsg2.setUnits("second")
if mibBuilder.loadTexts:
    dsgIfTimerTdsg2.setDescription("Operational Timeout. This is the timeout period for the DSG packets during normal operation of the DSG client. Default value is 10 minutes.")


class _DsgIfTimerTdsg3_Type(Unsigned32):
    """Custom type dsgIfTimerTdsg3 based on Unsigned32"""
    defaultValue = 300

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_DsgIfTimerTdsg3_Type.__name__ = "Unsigned32"
_DsgIfTimerTdsg3_Object = MibTableColumn
dsgIfTimerTdsg3 = _DsgIfTimerTdsg3_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 5, 4, 1, 4),
    _DsgIfTimerTdsg3_Type()
)
dsgIfTimerTdsg3.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dsgIfTimerTdsg3.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfTimerTdsg3.setUnits("second")
if mibBuilder.loadTexts:
    dsgIfTimerTdsg3.setDescription("Two-way retry timer. This is the retry timer that determines when the DSG client attempts to reconnect with the DSG Agent and established two-way connectivity. Default value is 5 minutes. The value 0 indicates that the client will continuously retry two-way operation.")


class _DsgIfTimerTdsg4_Type(Unsigned32):
    """Custom type dsgIfTimerTdsg4 based on Unsigned32"""
    defaultValue = 1800

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_DsgIfTimerTdsg4_Type.__name__ = "Unsigned32"
_DsgIfTimerTdsg4_Object = MibTableColumn
dsgIfTimerTdsg4 = _DsgIfTimerTdsg4_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 5, 4, 1, 5),
    _DsgIfTimerTdsg4_Type()
)
dsgIfTimerTdsg4.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dsgIfTimerTdsg4.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfTimerTdsg4.setUnits("second")
if mibBuilder.loadTexts:
    dsgIfTimerTdsg4.setDescription("One-way retry timer. The retry timer that determines when the client attempts to rescan for a DOCSIS downstream channel that contains DSG packets after a dsgIfTimerTdsg1 or dsgIfTimerTdsg2 timeout. Default value is 30 minutes. The value 0 indicates that the client will immediately begin scanning upon dsgIfTimerTdsg1 or dsgIfTimerTdsg2 timeout.")
_DsgIfTimerRowStatus_Type = RowStatus
_DsgIfTimerRowStatus_Object = MibTableColumn
dsgIfTimerRowStatus = _DsgIfTimerRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 1, 5, 4, 1, 6),
    _DsgIfTimerRowStatus_Type()
)
dsgIfTimerRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dsgIfTimerRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfTimerRowStatus.setDescription("The status of the row.")
_DsgIfMIBConformance_ObjectIdentity = ObjectIdentity
dsgIfMIBConformance = _DsgIfMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 2)
)
_DsgIfConformance_ObjectIdentity = ObjectIdentity
dsgIfConformance = _DsgIfConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 4)
)
_DsgIfGroups_ObjectIdentity = ObjectIdentity
dsgIfGroups = _DsgIfGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 4, 1)
)
_DsgIfCompliances_ObjectIdentity = ObjectIdentity
dsgIfCompliances = _DsgIfCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 4, 2)
)

# Managed Objects groups

dsgIfClassifierGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 4, 1, 1)
)
dsgIfClassifierGroup.setObjects(
      *(("DSG-IF-MIB", "dsgIfClassPriority"),
        ("DSG-IF-MIB", "dsgIfClassSrcIpAddrType"),
        ("DSG-IF-MIB", "dsgIfClassSrcIpAddr"),
        ("DSG-IF-MIB", "dsgIfClassSrcIpPrefixLength"),
        ("DSG-IF-MIB", "dsgIfClassDestIpAddressType"),
        ("DSG-IF-MIB", "dsgIfClassDestIpAddress"),
        ("DSG-IF-MIB", "dsgIfClassDestPortStart"),
        ("DSG-IF-MIB", "dsgIfClassDestPortEnd"),
        ("DSG-IF-MIB", "dsgIfClassRowStatus"),
        ("DSG-IF-MIB", "dsgIfClassIncludeInDCD"))
)
if mibBuilder.loadTexts:
    dsgIfClassifierGroup.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfClassifierGroup.setDescription("A collection of objects providing the classifier configuration.")

dsgIfBaseGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 4, 1, 2)
)
dsgIfBaseGroup.setObjects(
      *(("DSG-IF-MIB", "dsgIfTunnelGroupIndex"),
        ("DSG-IF-MIB", "dsgIfTunnelClientIdListIndex"),
        ("DSG-IF-MIB", "dsgIfTunnelMacAddress"),
        ("DSG-IF-MIB", "dsgIfTunnelServiceClassName"),
        ("DSG-IF-MIB", "dsgIfTunnelRowStatus"),
        ("DSG-IF-MIB", "dsgIfTunnelGrpDsIfIndex"),
        ("DSG-IF-MIB", "dsgIfTunnelGrpRulePriority"),
        ("DSG-IF-MIB", "dsgIfTunnelGrpUcidList"),
        ("DSG-IF-MIB", "dsgIfTunnelGrpVendorParamId"),
        ("DSG-IF-MIB", "dsgIfTunnelGrpRowStatus"),
        ("DSG-IF-MIB", "dsgIfDownTimerIndex"),
        ("DSG-IF-MIB", "dsgIfDownVendorParamId"),
        ("DSG-IF-MIB", "dsgIfDownChannelListIndex"),
        ("DSG-IF-MIB", "dsgIfDownEnableDCD"))
)
if mibBuilder.loadTexts:
    dsgIfBaseGroup.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfBaseGroup.setDescription("A collection of objects providing DSG Tunnel and Channel configuration.")

dsgIfDCDGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 4, 1, 3)
)
dsgIfDCDGroup.setObjects(
      *(("DSG-IF-MIB", "dsgIfClientIdType"),
        ("DSG-IF-MIB", "dsgIfClientIdValue"),
        ("DSG-IF-MIB", "dsgIfClientVendorParamId"),
        ("DSG-IF-MIB", "dsgIfClientRowStatus"),
        ("DSG-IF-MIB", "dsgIfVendorOUI"),
        ("DSG-IF-MIB", "dsgIfVendorValue"),
        ("DSG-IF-MIB", "dsgIfVendorRowStatus"),
        ("DSG-IF-MIB", "dsgIfChannelDsFreq"),
        ("DSG-IF-MIB", "dsgIfChannelRowStatus"),
        ("DSG-IF-MIB", "dsgIfTimerTdsg1"),
        ("DSG-IF-MIB", "dsgIfTimerTdsg2"),
        ("DSG-IF-MIB", "dsgIfTimerTdsg3"),
        ("DSG-IF-MIB", "dsgIfTimerTdsg4"),
        ("DSG-IF-MIB", "dsgIfTimerRowStatus"))
)
if mibBuilder.loadTexts:
    dsgIfDCDGroup.setStatus("current")
if mibBuilder.loadTexts:
    dsgIfDCDGroup.setDescription("A collection of objects providing Timers configuration.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

dsgIfBasicCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3, 4, 2, 1)
)
dsgIfBasicCompliance.setObjects(
      *(("DSG-IF-MIB", "dsgIfClassifierGroup"),
        ("DSG-IF-MIB", "dsgIfBaseGroup"),
        ("DSG-IF-MIB", "dsgIfDCDGroup"))
)
if mibBuilder.loadTexts:
    dsgIfBasicCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    dsgIfBasicCompliance.setDescription("The compliance statement for DOCSIS Set-top Gateway systems.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "DSG-IF-MIB",
    **{"dsgIfMIB": dsgIfMIB,
       "dsgIfMIBNotifications": dsgIfMIBNotifications,
       "dsgIfMIBObjects": dsgIfMIBObjects,
       "dsgIfClassifier": dsgIfClassifier,
       "dsgIfClassifierTable": dsgIfClassifierTable,
       "dsgIfClassifierEntry": dsgIfClassifierEntry,
       "dsgIfClassId": dsgIfClassId,
       "dsgIfClassPriority": dsgIfClassPriority,
       "dsgIfClassSrcIpAddrType": dsgIfClassSrcIpAddrType,
       "dsgIfClassSrcIpAddr": dsgIfClassSrcIpAddr,
       "dsgIfClassSrcIpPrefixLength": dsgIfClassSrcIpPrefixLength,
       "dsgIfClassDestIpAddressType": dsgIfClassDestIpAddressType,
       "dsgIfClassDestIpAddress": dsgIfClassDestIpAddress,
       "dsgIfClassDestPortStart": dsgIfClassDestPortStart,
       "dsgIfClassDestPortEnd": dsgIfClassDestPortEnd,
       "dsgIfClassRowStatus": dsgIfClassRowStatus,
       "dsgIfClassIncludeInDCD": dsgIfClassIncludeInDCD,
       "dsgIfTunnel": dsgIfTunnel,
       "dsgIfTunnelTable": dsgIfTunnelTable,
       "dsgIfTunnelEntry": dsgIfTunnelEntry,
       "dsgIfTunnelIndex": dsgIfTunnelIndex,
       "dsgIfTunnelGroupIndex": dsgIfTunnelGroupIndex,
       "dsgIfTunnelClientIdListIndex": dsgIfTunnelClientIdListIndex,
       "dsgIfTunnelMacAddress": dsgIfTunnelMacAddress,
       "dsgIfTunnelServiceClassName": dsgIfTunnelServiceClassName,
       "dsgIfTunnelRowStatus": dsgIfTunnelRowStatus,
       "dsgIfTunnelGrpToChannel": dsgIfTunnelGrpToChannel,
       "dsgIfTunnelGrpToChannelTable": dsgIfTunnelGrpToChannelTable,
       "dsgIfTunnelGrpToChannelEntry": dsgIfTunnelGrpToChannelEntry,
       "dsgIfTunnelGrpIndex": dsgIfTunnelGrpIndex,
       "dsgIfTunnelGrpChannelIndex": dsgIfTunnelGrpChannelIndex,
       "dsgIfTunnelGrpDsIfIndex": dsgIfTunnelGrpDsIfIndex,
       "dsgIfTunnelGrpRulePriority": dsgIfTunnelGrpRulePriority,
       "dsgIfTunnelGrpUcidList": dsgIfTunnelGrpUcidList,
       "dsgIfTunnelGrpVendorParamId": dsgIfTunnelGrpVendorParamId,
       "dsgIfTunnelGrpRowStatus": dsgIfTunnelGrpRowStatus,
       "dsgIfDownstreamChannel": dsgIfDownstreamChannel,
       "dsgIfDownstreamTable": dsgIfDownstreamTable,
       "dsgIfDownstreamEntry": dsgIfDownstreamEntry,
       "dsgIfDownTimerIndex": dsgIfDownTimerIndex,
       "dsgIfDownVendorParamId": dsgIfDownVendorParamId,
       "dsgIfDownChannelListIndex": dsgIfDownChannelListIndex,
       "dsgIfDownEnableDCD": dsgIfDownEnableDCD,
       "dsgIfDCD": dsgIfDCD,
       "dsgIfClientIdTable": dsgIfClientIdTable,
       "dsgIfClientIdEntry": dsgIfClientIdEntry,
       "dsgIfClientIdListIndex": dsgIfClientIdListIndex,
       "dsgIfClientIdIndex": dsgIfClientIdIndex,
       "dsgIfClientIdType": dsgIfClientIdType,
       "dsgIfClientIdValue": dsgIfClientIdValue,
       "dsgIfClientVendorParamId": dsgIfClientVendorParamId,
       "dsgIfClientRowStatus": dsgIfClientRowStatus,
       "dsgIfVendorParamTable": dsgIfVendorParamTable,
       "dsgIfVendorParamEntry": dsgIfVendorParamEntry,
       "dsgIfVendorParamId": dsgIfVendorParamId,
       "dsgIfVendorIndex": dsgIfVendorIndex,
       "dsgIfVendorOUI": dsgIfVendorOUI,
       "dsgIfVendorValue": dsgIfVendorValue,
       "dsgIfVendorRowStatus": dsgIfVendorRowStatus,
       "dsgIfChannelListTable": dsgIfChannelListTable,
       "dsgIfChannelListEntry": dsgIfChannelListEntry,
       "dsgIfChannelListIndex": dsgIfChannelListIndex,
       "dsgIfChannelIndex": dsgIfChannelIndex,
       "dsgIfChannelDsFreq": dsgIfChannelDsFreq,
       "dsgIfChannelRowStatus": dsgIfChannelRowStatus,
       "dsgIfTimerTable": dsgIfTimerTable,
       "dsgIfTimerEntry": dsgIfTimerEntry,
       "dsgIfTimerIndex": dsgIfTimerIndex,
       "dsgIfTimerTdsg1": dsgIfTimerTdsg1,
       "dsgIfTimerTdsg2": dsgIfTimerTdsg2,
       "dsgIfTimerTdsg3": dsgIfTimerTdsg3,
       "dsgIfTimerTdsg4": dsgIfTimerTdsg4,
       "dsgIfTimerRowStatus": dsgIfTimerRowStatus,
       "dsgIfMIBConformance": dsgIfMIBConformance,
       "dsgIfConformance": dsgIfConformance,
       "dsgIfGroups": dsgIfGroups,
       "dsgIfClassifierGroup": dsgIfClassifierGroup,
       "dsgIfBaseGroup": dsgIfBaseGroup,
       "dsgIfDCDGroup": dsgIfDCDGroup,
       "dsgIfCompliances": dsgIfCompliances,
       "dsgIfBasicCompliance": dsgIfBasicCompliance}
)
