# SNMP MIB module (CISCO-NETFLOW-LITE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-NETFLOW-LITE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:53:08 2026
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

(CiscoVrfName,
 Layer2Cos) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoVrfName",
    "Layer2Cos")

(Dscp,) = mibBuilder.importSymbols(
    "DIFFSERV-DSCP-TC",
    "Dscp")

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
 StorageType,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention")


# MODULE-IDENTITY

ciscoNetflowLiteMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 776)
)
if mibBuilder.loadTexts:
    ciscoNetflowLiteMIB.setRevisions(
        ("2011-09-14 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoNetflowLiteMIB.setLastUpdated("201109140000Z")
if mibBuilder.loadTexts:
    ciscoNetflowLiteMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoNetflowLiteMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoNetflowLiteMIB.setDescription("This MIB provides a method to configure Netflow-lite feature and get information in these areas: 1. Exporter config information and statistics. 2. Sampler config information. 3. Monitor config information and statistics. The following terms are used throughout this MIB: Flow A flow is defined as a unidirectional sequence of packets between a given source and destination endpoints. Network flows are highly granular; flow endpoints are identified both by IP address as well as by transport layer application port numbers. Netflow also utilizes the IP Protocol type, Type of Service (ToS) and the input interface identifier to uniquely identify flows. Netflow Netflow is a network protocol developed by Cisco to run on Cisco equipment for collecting IP traffic flow. With the Netflow feature enabled, Netflow records are generated, then exported in User Datagram Protocol(UDP) or Stream Control Transmission Protocol(SCTP) packets and collected using a Netflow collector. Netflow-lite A basic packet sampling Netflow based implementation. Exporter A device (for example, a router or a switch) with Netflow services enabled. The exporter monitors packets entering an observation point and creates flows out of these packets. The information from these flows are exported in the form of Flow Records to the collector. Template Netflow Version 9 Export format is template based. Version 9 record format consists of a packet header followed by at least one or more template or data FlowSets. A template FlowSet (collection of one or more template) provides a description of the fields that will be present in future data FlowSets. Templates provide an extensible design to the record format, a feature that should allow future enhancements to Netflow services without requiring concurrent changes to the basic flow-record format.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoNetflowLiteMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoNetflowLiteMIBNotifs = _CiscoNetflowLiteMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 0)
)
_CiscoNetflowLiteMIBObjects_ObjectIdentity = ObjectIdentity
ciscoNetflowLiteMIBObjects = _CiscoNetflowLiteMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1)
)
_CnlExporter_ObjectIdentity = ObjectIdentity
cnlExporter = _CnlExporter_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 1)
)
_CnlMaxExporterAllowed_Type = Unsigned32
_CnlMaxExporterAllowed_Object = MibScalar
cnlMaxExporterAllowed = _CnlMaxExporterAllowed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 1, 1),
    _CnlMaxExporterAllowed_Type()
)
cnlMaxExporterAllowed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnlMaxExporterAllowed.setStatus("current")
if mibBuilder.loadTexts:
    cnlMaxExporterAllowed.setDescription("Indicates the maximum number of entries that can be configured in cnlExporterTable. A value of zero indicates no limit on the numbers of entries in the cnlExporterTable.")
_CnlExporterTable_Object = MibTable
cnlExporterTable = _CnlExporterTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cnlExporterTable.setStatus("current")
if mibBuilder.loadTexts:
    cnlExporterTable.setDescription("Contains Netflow-lite exporter entries. A row is created for each Netflow-lite exporter configured in a device. A row cannot be removed when it's being used in cnlIfMonitorEntry.")
_CnlExporterEntry_Object = MibTableRow
cnlExporterEntry = _CnlExporterEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 1, 2, 1)
)
cnlExporterEntry.setIndexNames(
    (1, "CISCO-NETFLOW-LITE-MIB", "cnlExporterName"),
)
if mibBuilder.loadTexts:
    cnlExporterEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnlExporterEntry.setDescription("An entry containing the management information of Netflow-lite exporter.")


class _CnlExporterName_Type(SnmpAdminString):
    """Custom type cnlExporterName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CnlExporterName_Type.__name__ = "SnmpAdminString"
_CnlExporterName_Object = MibTableColumn
cnlExporterName = _CnlExporterName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 1, 2, 1, 1),
    _CnlExporterName_Type()
)
cnlExporterName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnlExporterName.setStatus("current")
if mibBuilder.loadTexts:
    cnlExporterName.setDescription("Exporter name identifying a particular Netflow-lite exporter configuration.")


class _CnlExportAddrType_Type(InetAddressType):
    """Custom type cnlExportAddrType based on InetAddressType"""
    defaultValue = 1


_CnlExportAddrType_Type.__name__ = "InetAddressType"
_CnlExportAddrType_Object = MibTableColumn
cnlExportAddrType = _CnlExportAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 1, 2, 1, 2),
    _CnlExportAddrType_Type()
)
cnlExportAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnlExportAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cnlExportAddrType.setDescription("Specifies the type of IP address used by cnlExportDestinationAddr and cnlExportSourceAddr.")
_CnlExportDestinationAddr_Type = InetAddress
_CnlExportDestinationAddr_Object = MibTableColumn
cnlExportDestinationAddr = _CnlExportDestinationAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 1, 2, 1, 3),
    _CnlExportDestinationAddr_Type()
)
cnlExportDestinationAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnlExportDestinationAddr.setStatus("current")
if mibBuilder.loadTexts:
    cnlExportDestinationAddr.setDescription("Specifies the Netflow-lite collector's IP address, used to construct the L3 header of export packet. The type of this address is determined by the cnlExportAddrType object.")


class _CnlExportDestinationUdpPort_Type(InetPortNumber):
    """Custom type cnlExportDestinationUdpPort based on InetPortNumber"""
    defaultValue = 0


_CnlExportDestinationUdpPort_Type.__name__ = "InetPortNumber"
_CnlExportDestinationUdpPort_Object = MibTableColumn
cnlExportDestinationUdpPort = _CnlExportDestinationUdpPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 1, 2, 1, 4),
    _CnlExportDestinationUdpPort_Type()
)
cnlExportDestinationUdpPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnlExportDestinationUdpPort.setStatus("current")
if mibBuilder.loadTexts:
    cnlExportDestinationUdpPort.setDescription("Specifies the collector's UDP port, on which the remote collector can listen for export packets.")


class _CnlExportDestinationUdpLoadShare_Type(Unsigned32):
    """Custom type cnlExportDestinationUdpLoadShare based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16),
    )


_CnlExportDestinationUdpLoadShare_Type.__name__ = "Unsigned32"
_CnlExportDestinationUdpLoadShare_Object = MibTableColumn
cnlExportDestinationUdpLoadShare = _CnlExportDestinationUdpLoadShare_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 1, 2, 1, 5),
    _CnlExportDestinationUdpLoadShare_Type()
)
cnlExportDestinationUdpLoadShare.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnlExportDestinationUdpLoadShare.setStatus("current")
if mibBuilder.loadTexts:
    cnlExportDestinationUdpLoadShare.setDescription("Specifies the number of destination UDP ports used for load sharing. The export datagrams will use a UDP destination port number that round robins between a set of consecutive destination UDP port numbers starting with based UDP port specified by cnlExportDestinationUdpPort.")
_CnlExportSourceAddr_Type = InetAddress
_CnlExportSourceAddr_Object = MibTableColumn
cnlExportSourceAddr = _CnlExportSourceAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 1, 2, 1, 6),
    _CnlExportSourceAddr_Type()
)
cnlExportSourceAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnlExportSourceAddr.setStatus("current")
if mibBuilder.loadTexts:
    cnlExportSourceAddr.setDescription("Specifies the source IP address used in export packet L3 header. The type of this address is determined by the cnlExportAddrType object.")
_CnlExportSourceUdpPort_Type = InetPortNumber
_CnlExportSourceUdpPort_Object = MibTableColumn
cnlExportSourceUdpPort = _CnlExportSourceUdpPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 1, 2, 1, 7),
    _CnlExportSourceUdpPort_Type()
)
cnlExportSourceUdpPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnlExportSourceUdpPort.setStatus("current")
if mibBuilder.loadTexts:
    cnlExportSourceUdpPort.setDescription("Specifies the source UDP port used in export packets.")


class _CnlExportVrf_Type(CiscoVrfName):
    """Custom type cnlExportVrf based on CiscoVrfName"""
    defaultValue = OctetString("")


_CnlExportVrf_Type.__name__ = "CiscoVrfName"
_CnlExportVrf_Object = MibTableColumn
cnlExportVrf = _CnlExportVrf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 1, 2, 1, 8),
    _CnlExportVrf_Type()
)
cnlExportVrf.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnlExportVrf.setStatus("current")
if mibBuilder.loadTexts:
    cnlExportVrf.setDescription("Specifies the Virtual Routing and Forwarding (VRF) domain of the collector. A zero length string indicates that there is no VRF domain configured and the default VRF domain is used.")


class _CnlExportTtl_Type(Unsigned32):
    """Custom type cnlExportTtl based on Unsigned32"""
    defaultValue = 254

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 254),
    )


_CnlExportTtl_Type.__name__ = "Unsigned32"
_CnlExportTtl_Object = MibTableColumn
cnlExportTtl = _CnlExportTtl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 1, 2, 1, 9),
    _CnlExportTtl_Type()
)
cnlExportTtl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnlExportTtl.setStatus("current")
if mibBuilder.loadTexts:
    cnlExportTtl.setDescription("Specifies the Time To Live (TTL) value to be used in the export packet header.")


class _CnlExportCos_Type(Layer2Cos):
    """Custom type cnlExportCos based on Layer2Cos"""
    defaultValue = 0


_CnlExportCos_Type.__name__ = "Layer2Cos"
_CnlExportCos_Object = MibTableColumn
cnlExportCos = _CnlExportCos_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 1, 2, 1, 10),
    _CnlExportCos_Type()
)
cnlExportCos.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnlExportCos.setStatus("current")
if mibBuilder.loadTexts:
    cnlExportCos.setDescription("Specifies the Class of Service (CoS) value of the export packet header.")


class _CnlExportDscp_Type(Dscp):
    """Custom type cnlExportDscp based on Dscp"""
    defaultValue = 0


_CnlExportDscp_Type.__name__ = "Dscp"
_CnlExportDscp_Object = MibTableColumn
cnlExportDscp = _CnlExportDscp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 1, 2, 1, 11),
    _CnlExportDscp_Type()
)
cnlExportDscp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnlExportDscp.setStatus("current")
if mibBuilder.loadTexts:
    cnlExportDscp.setDescription("Specifies the Differentiated Services Code-Point (DSCP) value of the export packet header.")


class _CnlExportTemplateTimeout_Type(Unsigned32):
    """Custom type cnlExportTemplateTimeout based on Unsigned32"""
    defaultValue = 1800


_CnlExportTemplateTimeout_Type.__name__ = "Unsigned32"
_CnlExportTemplateTimeout_Object = MibTableColumn
cnlExportTemplateTimeout = _CnlExportTemplateTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 1, 2, 1, 12),
    _CnlExportTemplateTimeout_Type()
)
cnlExportTemplateTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnlExportTemplateTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cnlExportTemplateTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cnlExportTemplateTimeout.setDescription("The maximum time the template data can exist in queue before it's exported out.")


class _CnlExportSamplerTableTimeout_Type(Unsigned32):
    """Custom type cnlExportSamplerTableTimeout based on Unsigned32"""
    defaultValue = 1800


_CnlExportSamplerTableTimeout_Type.__name__ = "Unsigned32"
_CnlExportSamplerTableTimeout_Object = MibTableColumn
cnlExportSamplerTableTimeout = _CnlExportSamplerTableTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 1, 2, 1, 13),
    _CnlExportSamplerTableTimeout_Type()
)
cnlExportSamplerTableTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnlExportSamplerTableTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cnlExportSamplerTableTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cnlExportSamplerTableTimeout.setDescription("The maximum time the sampler table data can exist in queue before it's exported out.")


class _CnlExportInterfaceTableTimeout_Type(Unsigned32):
    """Custom type cnlExportInterfaceTableTimeout based on Unsigned32"""
    defaultValue = 1800


_CnlExportInterfaceTableTimeout_Type.__name__ = "Unsigned32"
_CnlExportInterfaceTableTimeout_Object = MibTableColumn
cnlExportInterfaceTableTimeout = _CnlExportInterfaceTableTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 1, 2, 1, 14),
    _CnlExportInterfaceTableTimeout_Type()
)
cnlExportInterfaceTableTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnlExportInterfaceTableTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cnlExportInterfaceTableTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cnlExportInterfaceTableTimeout.setDescription("The maximum time the interface table data can exist in queue table before it's exported out.")


class _CnlExportProtocol_Type(Integer32):
    """Custom type cnlExportProtocol based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("ipFix", 1),
          ("netflowV9", 2))
    )


_CnlExportProtocol_Type.__name__ = "Integer32"
_CnlExportProtocol_Object = MibTableColumn
cnlExportProtocol = _CnlExportProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 1, 2, 1, 15),
    _CnlExportProtocol_Type()
)
cnlExportProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnlExportProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cnlExportProtocol.setDescription("Specifies the Netflow data export protocol. ipFix: The IP Flow Information Export protocol. netflowV9: Netflow services export protocol version 9.")
_CnlPacketExported_Type = Counter64
_CnlPacketExported_Object = MibTableColumn
cnlPacketExported = _CnlPacketExported_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 1, 2, 1, 16),
    _CnlPacketExported_Type()
)
cnlPacketExported.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnlPacketExported.setStatus("current")
if mibBuilder.loadTexts:
    cnlPacketExported.setDescription("The total number of packets which have been exported.")


class _CnlExporterStorageType_Type(StorageType):
    """Custom type cnlExporterStorageType based on StorageType"""
    defaultValue = 2


_CnlExporterStorageType_Type.__name__ = "StorageType"
_CnlExporterStorageType_Object = MibTableColumn
cnlExporterStorageType = _CnlExporterStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 1, 2, 1, 17),
    _CnlExporterStorageType_Type()
)
cnlExporterStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnlExporterStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cnlExporterStorageType.setDescription("Specifies the storage type for this conceptual row.")
_CnlExporterRowStatus_Type = RowStatus
_CnlExporterRowStatus_Object = MibTableColumn
cnlExporterRowStatus = _CnlExporterRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 1, 2, 1, 18),
    _CnlExporterRowStatus_Type()
)
cnlExporterRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnlExporterRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cnlExporterRowStatus.setDescription("The status of this conceptual row. The new entry can be created by setting this object value to 'createAndGo'. The entry may not be deleted via by setting its value to 'destroy' if the value of cnlExporterName is used in cnlIfExporterName. When rows in 'active', all writable objects can be modified.")
_CnlSampler_ObjectIdentity = ObjectIdentity
cnlSampler = _CnlSampler_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 2)
)
_CnlMaxSamplerAllowed_Type = Unsigned32
_CnlMaxSamplerAllowed_Object = MibScalar
cnlMaxSamplerAllowed = _CnlMaxSamplerAllowed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 2, 1),
    _CnlMaxSamplerAllowed_Type()
)
cnlMaxSamplerAllowed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnlMaxSamplerAllowed.setStatus("current")
if mibBuilder.loadTexts:
    cnlMaxSamplerAllowed.setDescription("Indicates the maximum number of entries that can be configured in cnlSamplerTable. A value of zero indicates no limit on the numbers of entries in the cnlSamplerTable.")
_CnlSamplerTable_Object = MibTable
cnlSamplerTable = _CnlSamplerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cnlSamplerTable.setStatus("current")
if mibBuilder.loadTexts:
    cnlSamplerTable.setDescription("Contains Netflow-lite sampler entries. A row is created for each Netflow-lite sampler configured in a device. A row cannot be removed when it's being used in cnlIfMonitorEntry.")
_CnlSamplerEntry_Object = MibTableRow
cnlSamplerEntry = _CnlSamplerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 2, 2, 1)
)
cnlSamplerEntry.setIndexNames(
    (1, "CISCO-NETFLOW-LITE-MIB", "cnlSamplerName"),
)
if mibBuilder.loadTexts:
    cnlSamplerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnlSamplerEntry.setDescription("An entry containing the management information of Netflow-lite sampler.")


class _CnlSamplerName_Type(SnmpAdminString):
    """Custom type cnlSamplerName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CnlSamplerName_Type.__name__ = "SnmpAdminString"
_CnlSamplerName_Object = MibTableColumn
cnlSamplerName = _CnlSamplerName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 2, 2, 1, 1),
    _CnlSamplerName_Type()
)
cnlSamplerName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnlSamplerName.setStatus("current")
if mibBuilder.loadTexts:
    cnlSamplerName.setDescription("Sampler name identifying a particular Netflow-lite sampler configuration.")


class _CnlSamplerPacketRate_Type(Unsigned32):
    """Custom type cnlSamplerPacketRate based on Unsigned32"""
    defaultValue = 1


_CnlSamplerPacketRate_Type.__name__ = "Unsigned32"
_CnlSamplerPacketRate_Object = MibTableColumn
cnlSamplerPacketRate = _CnlSamplerPacketRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 2, 2, 1, 2),
    _CnlSamplerPacketRate_Type()
)
cnlSamplerPacketRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnlSamplerPacketRate.setStatus("current")
if mibBuilder.loadTexts:
    cnlSamplerPacketRate.setDescription("Specifies packet being sampled at 1-in-N packets rate in powers of 2, for example, 1-in-64.")


class _CnlSamplerPacketSectionSize_Type(Unsigned32):
    """Custom type cnlSamplerPacketSectionSize based on Unsigned32"""
    defaultValue = 64


_CnlSamplerPacketSectionSize_Type.__name__ = "Unsigned32"
_CnlSamplerPacketSectionSize_Object = MibTableColumn
cnlSamplerPacketSectionSize = _CnlSamplerPacketSectionSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 2, 2, 1, 3),
    _CnlSamplerPacketSectionSize_Type()
)
cnlSamplerPacketSectionSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnlSamplerPacketSectionSize.setStatus("current")
if mibBuilder.loadTexts:
    cnlSamplerPacketSectionSize.setUnits("bytes")
if mibBuilder.loadTexts:
    cnlSamplerPacketSectionSize.setDescription("Specifies length of packet section that was extracted for export.")


class _CnlSamplerPacketOffset_Type(Unsigned32):
    """Custom type cnlSamplerPacketOffset based on Unsigned32"""
    defaultValue = 0


_CnlSamplerPacketOffset_Type.__name__ = "Unsigned32"
_CnlSamplerPacketOffset_Object = MibTableColumn
cnlSamplerPacketOffset = _CnlSamplerPacketOffset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 2, 2, 1, 4),
    _CnlSamplerPacketOffset_Type()
)
cnlSamplerPacketOffset.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnlSamplerPacketOffset.setStatus("current")
if mibBuilder.loadTexts:
    cnlSamplerPacketOffset.setDescription("Specifies the starting offset of packet section that was extracted for export.")


class _CnlSamplerStorageType_Type(StorageType):
    """Custom type cnlSamplerStorageType based on StorageType"""
    defaultValue = 2


_CnlSamplerStorageType_Type.__name__ = "StorageType"
_CnlSamplerStorageType_Object = MibTableColumn
cnlSamplerStorageType = _CnlSamplerStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 2, 2, 1, 5),
    _CnlSamplerStorageType_Type()
)
cnlSamplerStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnlSamplerStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cnlSamplerStorageType.setDescription("Specifies the storage type for this conceptual row.")
_CnlSamplerRowStatus_Type = RowStatus
_CnlSamplerRowStatus_Object = MibTableColumn
cnlSamplerRowStatus = _CnlSamplerRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 2, 2, 1, 6),
    _CnlSamplerRowStatus_Type()
)
cnlSamplerRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnlSamplerRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cnlSamplerRowStatus.setDescription("The status of this conceptual row. The new entry can be created by setting this object value to 'createAndGo'. The entry may not be deleted via by setting its value to 'destroy' if this sampler is used in cnlIfSamplerName. When rows in 'active', all writable objects can be modified.")
_CnlMonitor_ObjectIdentity = ObjectIdentity
cnlMonitor = _CnlMonitor_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 3)
)
_CnlIfMonitorTable_Object = MibTable
cnlIfMonitorTable = _CnlIfMonitorTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cnlIfMonitorTable.setStatus("current")
if mibBuilder.loadTexts:
    cnlIfMonitorTable.setDescription("Contains Netflow-lite monitor entries. A row is created to activate traffic sampling on the interface.")
_CnlIfMonitorEntry_Object = MibTableRow
cnlIfMonitorEntry = _CnlIfMonitorEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 3, 1, 1)
)
cnlIfMonitorEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (1, "CISCO-NETFLOW-LITE-MIB", "cnlIfMonitorSessionName"),
)
if mibBuilder.loadTexts:
    cnlIfMonitorEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnlIfMonitorEntry.setDescription("An entry containing the management information of Netflow-lite monitor.")


class _CnlIfMonitorSessionName_Type(SnmpAdminString):
    """Custom type cnlIfMonitorSessionName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CnlIfMonitorSessionName_Type.__name__ = "SnmpAdminString"
_CnlIfMonitorSessionName_Object = MibTableColumn
cnlIfMonitorSessionName = _CnlIfMonitorSessionName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 3, 1, 1, 1),
    _CnlIfMonitorSessionName_Type()
)
cnlIfMonitorSessionName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnlIfMonitorSessionName.setStatus("current")
if mibBuilder.loadTexts:
    cnlIfMonitorSessionName.setDescription("Monitor session name identifying a particular Netflow-lite monitor configuration.")


class _CnlIfMonitorActiveStatus_Type(Integer32):
    """Custom type cnlIfMonitorActiveStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("inactive", 2))
    )


_CnlIfMonitorActiveStatus_Type.__name__ = "Integer32"
_CnlIfMonitorActiveStatus_Object = MibTableColumn
cnlIfMonitorActiveStatus = _CnlIfMonitorActiveStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 3, 1, 1, 2),
    _CnlIfMonitorActiveStatus_Type()
)
cnlIfMonitorActiveStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnlIfMonitorActiveStatus.setStatus("current")
if mibBuilder.loadTexts:
    cnlIfMonitorActiveStatus.setDescription("Indicates current monitor is in active status or not. active(1) : means monitor parameters meet mandatory requirement, it is in active mode. inactive(2): means monitor is not in active mode.")
_CnlIfSamplerName_Type = SnmpAdminString
_CnlIfSamplerName_Object = MibTableColumn
cnlIfSamplerName = _CnlIfSamplerName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 3, 1, 1, 3),
    _CnlIfSamplerName_Type()
)
cnlIfSamplerName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnlIfSamplerName.setStatus("current")
if mibBuilder.loadTexts:
    cnlIfSamplerName.setDescription("Specifies one existing Sampler entry by name, the sampler object value will be used to configure interface sampling parameters.")
_CnlIfExporterName_Type = SnmpAdminString
_CnlIfExporterName_Object = MibTableColumn
cnlIfExporterName = _CnlIfExporterName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 3, 1, 1, 4),
    _CnlIfExporterName_Type()
)
cnlIfExporterName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnlIfExporterName.setStatus("current")
if mibBuilder.loadTexts:
    cnlIfExporterName.setDescription("Specifies one existing Exporter entry by name, the exporter object value will be used to construct export packet header")


class _CnlIfAveragePacketSize_Type(Unsigned32):
    """Custom type cnlIfAveragePacketSize based on Unsigned32"""
    defaultValue = 0


_CnlIfAveragePacketSize_Type.__name__ = "Unsigned32"
_CnlIfAveragePacketSize_Object = MibTableColumn
cnlIfAveragePacketSize = _CnlIfAveragePacketSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 3, 1, 1, 5),
    _CnlIfAveragePacketSize_Type()
)
cnlIfAveragePacketSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnlIfAveragePacketSize.setStatus("current")
if mibBuilder.loadTexts:
    cnlIfAveragePacketSize.setDescription("Specifies average packet size expected at the observation point. Used in tuning the time based sampling interval. Default value 0, indicates system automatically calculate the average packet size at the interface.")
_CnlIfAveragePacketSizeObserved_Type = Unsigned32
_CnlIfAveragePacketSizeObserved_Object = MibTableColumn
cnlIfAveragePacketSizeObserved = _CnlIfAveragePacketSizeObserved_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 3, 1, 1, 6),
    _CnlIfAveragePacketSizeObserved_Type()
)
cnlIfAveragePacketSizeObserved.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnlIfAveragePacketSizeObserved.setStatus("current")
if mibBuilder.loadTexts:
    cnlIfAveragePacketSizeObserved.setDescription("The average packet size calculated at the interface. Used in tuning the time based sampling interval.")
_CnlIfAveragePacketSizeUsed_Type = Unsigned32
_CnlIfAveragePacketSizeUsed_Object = MibTableColumn
cnlIfAveragePacketSizeUsed = _CnlIfAveragePacketSizeUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 3, 1, 1, 7),
    _CnlIfAveragePacketSizeUsed_Type()
)
cnlIfAveragePacketSizeUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnlIfAveragePacketSizeUsed.setStatus("current")
if mibBuilder.loadTexts:
    cnlIfAveragePacketSizeUsed.setDescription("The average packet size used in tuning the time based in tuning sampling performance.")
_CnlIfMonitorPktsObserved_Type = Counter64
_CnlIfMonitorPktsObserved_Object = MibTableColumn
cnlIfMonitorPktsObserved = _CnlIfMonitorPktsObserved_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 3, 1, 1, 8),
    _CnlIfMonitorPktsObserved_Type()
)
cnlIfMonitorPktsObserved.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnlIfMonitorPktsObserved.setStatus("current")
if mibBuilder.loadTexts:
    cnlIfMonitorPktsObserved.setDescription("The total number of packets is observed at the interface.")
_CnlIfMonitorPktsExported_Type = Counter64
_CnlIfMonitorPktsExported_Object = MibTableColumn
cnlIfMonitorPktsExported = _CnlIfMonitorPktsExported_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 3, 1, 1, 9),
    _CnlIfMonitorPktsExported_Type()
)
cnlIfMonitorPktsExported.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnlIfMonitorPktsExported.setStatus("current")
if mibBuilder.loadTexts:
    cnlIfMonitorPktsExported.setDescription("The total number of exported packets for this monitor session.")
_CnlIfMonitorPktsDropped_Type = Counter64
_CnlIfMonitorPktsDropped_Object = MibTableColumn
cnlIfMonitorPktsDropped = _CnlIfMonitorPktsDropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 3, 1, 1, 10),
    _CnlIfMonitorPktsDropped_Type()
)
cnlIfMonitorPktsDropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnlIfMonitorPktsDropped.setStatus("current")
if mibBuilder.loadTexts:
    cnlIfMonitorPktsDropped.setDescription("The total number of dropped packets for this monitor session.")


class _CnlIfMonitorStorageType_Type(StorageType):
    """Custom type cnlIfMonitorStorageType based on StorageType"""
    defaultValue = 2


_CnlIfMonitorStorageType_Type.__name__ = "StorageType"
_CnlIfMonitorStorageType_Object = MibTableColumn
cnlIfMonitorStorageType = _CnlIfMonitorStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 3, 1, 1, 11),
    _CnlIfMonitorStorageType_Type()
)
cnlIfMonitorStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnlIfMonitorStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cnlIfMonitorStorageType.setDescription("Specifies the storage type for this conceptual row.")
_CnlIfMonitorRowStatus_Type = RowStatus
_CnlIfMonitorRowStatus_Object = MibTableColumn
cnlIfMonitorRowStatus = _CnlIfMonitorRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 1, 3, 1, 1, 12),
    _CnlIfMonitorRowStatus_Type()
)
cnlIfMonitorRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnlIfMonitorRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cnlIfMonitorRowStatus.setDescription("The status of this conceptual row. The new entry can be created by setting this object value to 'createAndGo'. The entry can be deleted via by setting its value to 'destroy'. When rows in 'active', all writable objects can be modified.")
_CiscoNetflowLiteMIBConform_ObjectIdentity = ObjectIdentity
ciscoNetflowLiteMIBConform = _CiscoNetflowLiteMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 2)
)
_CiscoNetflowLiteMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoNetflowLiteMIBCompliances = _CiscoNetflowLiteMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 2, 1)
)
_CiscoNetflowLiteMIBGroups_ObjectIdentity = ObjectIdentity
ciscoNetflowLiteMIBGroups = _CiscoNetflowLiteMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 2, 2)
)

# Managed Objects groups

cnlExporterInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 2, 2, 1)
)
cnlExporterInfoGroup.setObjects(
      *(("CISCO-NETFLOW-LITE-MIB", "cnlMaxExporterAllowed"),
        ("CISCO-NETFLOW-LITE-MIB", "cnlExportAddrType"),
        ("CISCO-NETFLOW-LITE-MIB", "cnlExportDestinationAddr"),
        ("CISCO-NETFLOW-LITE-MIB", "cnlExportDestinationUdpPort"),
        ("CISCO-NETFLOW-LITE-MIB", "cnlExportDestinationUdpLoadShare"),
        ("CISCO-NETFLOW-LITE-MIB", "cnlExportSourceAddr"),
        ("CISCO-NETFLOW-LITE-MIB", "cnlExportSourceUdpPort"),
        ("CISCO-NETFLOW-LITE-MIB", "cnlExportVrf"),
        ("CISCO-NETFLOW-LITE-MIB", "cnlExportTtl"),
        ("CISCO-NETFLOW-LITE-MIB", "cnlExportCos"),
        ("CISCO-NETFLOW-LITE-MIB", "cnlExportDscp"),
        ("CISCO-NETFLOW-LITE-MIB", "cnlExportTemplateTimeout"),
        ("CISCO-NETFLOW-LITE-MIB", "cnlExportSamplerTableTimeout"),
        ("CISCO-NETFLOW-LITE-MIB", "cnlExportInterfaceTableTimeout"),
        ("CISCO-NETFLOW-LITE-MIB", "cnlExportProtocol"),
        ("CISCO-NETFLOW-LITE-MIB", "cnlPacketExported"),
        ("CISCO-NETFLOW-LITE-MIB", "cnlExporterStorageType"),
        ("CISCO-NETFLOW-LITE-MIB", "cnlExporterRowStatus"))
)
if mibBuilder.loadTexts:
    cnlExporterInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cnlExporterInfoGroup.setDescription("A collection of objects providing information and configuration of the Netflow-lite Exporter.")

cnlSamplerInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 2, 2, 2)
)
cnlSamplerInfoGroup.setObjects(
      *(("CISCO-NETFLOW-LITE-MIB", "cnlMaxSamplerAllowed"),
        ("CISCO-NETFLOW-LITE-MIB", "cnlSamplerPacketRate"),
        ("CISCO-NETFLOW-LITE-MIB", "cnlSamplerPacketSectionSize"),
        ("CISCO-NETFLOW-LITE-MIB", "cnlSamplerPacketOffset"),
        ("CISCO-NETFLOW-LITE-MIB", "cnlSamplerStorageType"),
        ("CISCO-NETFLOW-LITE-MIB", "cnlSamplerRowStatus"))
)
if mibBuilder.loadTexts:
    cnlSamplerInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cnlSamplerInfoGroup.setDescription("A collection of objects providing information and configuration of the Netflow-lite Sampler.")

cnlIfMonitorInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 2, 2, 3)
)
cnlIfMonitorInfoGroup.setObjects(
      *(("CISCO-NETFLOW-LITE-MIB", "cnlIfMonitorActiveStatus"),
        ("CISCO-NETFLOW-LITE-MIB", "cnlIfSamplerName"),
        ("CISCO-NETFLOW-LITE-MIB", "cnlIfExporterName"),
        ("CISCO-NETFLOW-LITE-MIB", "cnlIfAveragePacketSize"),
        ("CISCO-NETFLOW-LITE-MIB", "cnlIfAveragePacketSizeObserved"),
        ("CISCO-NETFLOW-LITE-MIB", "cnlIfAveragePacketSizeUsed"),
        ("CISCO-NETFLOW-LITE-MIB", "cnlIfMonitorPktsObserved"),
        ("CISCO-NETFLOW-LITE-MIB", "cnlIfMonitorPktsExported"),
        ("CISCO-NETFLOW-LITE-MIB", "cnlIfMonitorPktsDropped"),
        ("CISCO-NETFLOW-LITE-MIB", "cnlIfMonitorStorageType"),
        ("CISCO-NETFLOW-LITE-MIB", "cnlIfMonitorRowStatus"))
)
if mibBuilder.loadTexts:
    cnlIfMonitorInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cnlIfMonitorInfoGroup.setDescription("A collection of objects providing information and configuration of the Netflow-lite Monitor.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoNetflowLiteMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 776, 2, 1, 1)
)
ciscoNetflowLiteMIBCompliance.setObjects(
      *(("CISCO-NETFLOW-LITE-MIB", "cnlExporterInfoGroup"),
        ("CISCO-NETFLOW-LITE-MIB", "cnlSamplerInfoGroup"),
        ("CISCO-NETFLOW-LITE-MIB", "cnlIfMonitorInfoGroup"))
)
if mibBuilder.loadTexts:
    ciscoNetflowLiteMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNetflowLiteMIBCompliance.setDescription("This is a default module-compliance containing default object groups.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-NETFLOW-LITE-MIB",
    **{"ciscoNetflowLiteMIB": ciscoNetflowLiteMIB,
       "ciscoNetflowLiteMIBNotifs": ciscoNetflowLiteMIBNotifs,
       "ciscoNetflowLiteMIBObjects": ciscoNetflowLiteMIBObjects,
       "cnlExporter": cnlExporter,
       "cnlMaxExporterAllowed": cnlMaxExporterAllowed,
       "cnlExporterTable": cnlExporterTable,
       "cnlExporterEntry": cnlExporterEntry,
       "cnlExporterName": cnlExporterName,
       "cnlExportAddrType": cnlExportAddrType,
       "cnlExportDestinationAddr": cnlExportDestinationAddr,
       "cnlExportDestinationUdpPort": cnlExportDestinationUdpPort,
       "cnlExportDestinationUdpLoadShare": cnlExportDestinationUdpLoadShare,
       "cnlExportSourceAddr": cnlExportSourceAddr,
       "cnlExportSourceUdpPort": cnlExportSourceUdpPort,
       "cnlExportVrf": cnlExportVrf,
       "cnlExportTtl": cnlExportTtl,
       "cnlExportCos": cnlExportCos,
       "cnlExportDscp": cnlExportDscp,
       "cnlExportTemplateTimeout": cnlExportTemplateTimeout,
       "cnlExportSamplerTableTimeout": cnlExportSamplerTableTimeout,
       "cnlExportInterfaceTableTimeout": cnlExportInterfaceTableTimeout,
       "cnlExportProtocol": cnlExportProtocol,
       "cnlPacketExported": cnlPacketExported,
       "cnlExporterStorageType": cnlExporterStorageType,
       "cnlExporterRowStatus": cnlExporterRowStatus,
       "cnlSampler": cnlSampler,
       "cnlMaxSamplerAllowed": cnlMaxSamplerAllowed,
       "cnlSamplerTable": cnlSamplerTable,
       "cnlSamplerEntry": cnlSamplerEntry,
       "cnlSamplerName": cnlSamplerName,
       "cnlSamplerPacketRate": cnlSamplerPacketRate,
       "cnlSamplerPacketSectionSize": cnlSamplerPacketSectionSize,
       "cnlSamplerPacketOffset": cnlSamplerPacketOffset,
       "cnlSamplerStorageType": cnlSamplerStorageType,
       "cnlSamplerRowStatus": cnlSamplerRowStatus,
       "cnlMonitor": cnlMonitor,
       "cnlIfMonitorTable": cnlIfMonitorTable,
       "cnlIfMonitorEntry": cnlIfMonitorEntry,
       "cnlIfMonitorSessionName": cnlIfMonitorSessionName,
       "cnlIfMonitorActiveStatus": cnlIfMonitorActiveStatus,
       "cnlIfSamplerName": cnlIfSamplerName,
       "cnlIfExporterName": cnlIfExporterName,
       "cnlIfAveragePacketSize": cnlIfAveragePacketSize,
       "cnlIfAveragePacketSizeObserved": cnlIfAveragePacketSizeObserved,
       "cnlIfAveragePacketSizeUsed": cnlIfAveragePacketSizeUsed,
       "cnlIfMonitorPktsObserved": cnlIfMonitorPktsObserved,
       "cnlIfMonitorPktsExported": cnlIfMonitorPktsExported,
       "cnlIfMonitorPktsDropped": cnlIfMonitorPktsDropped,
       "cnlIfMonitorStorageType": cnlIfMonitorStorageType,
       "cnlIfMonitorRowStatus": cnlIfMonitorRowStatus,
       "ciscoNetflowLiteMIBConform": ciscoNetflowLiteMIBConform,
       "ciscoNetflowLiteMIBCompliances": ciscoNetflowLiteMIBCompliances,
       "ciscoNetflowLiteMIBCompliance": ciscoNetflowLiteMIBCompliance,
       "ciscoNetflowLiteMIBGroups": ciscoNetflowLiteMIBGroups,
       "cnlExporterInfoGroup": cnlExporterInfoGroup,
       "cnlSamplerInfoGroup": cnlSamplerInfoGroup,
       "cnlIfMonitorInfoGroup": cnlIfMonitorInfoGroup}
)
