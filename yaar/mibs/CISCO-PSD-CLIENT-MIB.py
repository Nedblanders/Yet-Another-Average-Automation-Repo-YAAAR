# SNMP MIB module (CISCO-PSD-CLIENT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-PSD-CLIENT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:58:29 2026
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
 PhysAddress,
 RowStatus,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoPsdClientMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 495)
)
if mibBuilder.loadTexts:
    ciscoPsdClientMIB.setRevisions(
        ("2005-08-24 18:00",)
    )
if mibBuilder.loadTexts:
    ciscoPsdClientMIB.setLastUpdated("200508241800Z")
if mibBuilder.loadTexts:
    ciscoPsdClientMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoPsdClientMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-gprs@cisco.com")
if mibBuilder.loadTexts:
    ciscoPsdClientMIB.setDescription("This MIB module manages the client side functionality of the Persistent Storage Device(PSD). This MIB instrumentation is for configuring data-store(PSD client) feature on GGSN and monitoring the state of the PSD server(up/down/full). The Cisco Persistent Storage Device(PSD) is an extension to existing storage on the Cisco Content Services Gateway(CSG). The GGSN currently allows sending of the CDRs to an active CG, while allowing up to two standby CG's to be configured. When all the configured CG's become unavailable, the CDRs get stored at the GGSN and start using up GGSN resources such as memory. As the amount of memory is limited on GGSN and failure of GGSN shall lead to losing these stored CDRs. Using PSD as temporary storage, shall avoid losses due to these problems. When all the configured CG's are unavailable, GGSN needs to backup the live closed CDR's to a PSD. When any of the CG's shall become available, GGSN shall retrieve the stored CDR's automatically from the PSD and forwards them to the active CG. PSD supports the charging protocol(GTP'), version 0 with a few private extensions, which is used to facilitate the required functionality via UDP. Acronyms and terms: CDR Call Detail Record CID Charging Identification CG Charging Gateway CGF Charging Gateway Functionality DS Data-Store ETSI European Telecommunications Standards Institute Ga Name of the interface between SGSN/GGSN and CG Gi Name of the interface between GGSN and PDN Gn Name of the interface between GGSN and SGSN G-CDR Gateway GPRS Support Node-Call Detail Record GGSN Gateway GPRS Support Node GPRS General Packet Radio Service GSM Global System for Mobile communication GTP GPRS Tunneling Protocol GTP' GTP enhanced for charging IE Information Element MS Mobile Station PDN Packet Data Network PDP Packet Data Protocol SGSN Serving GPRS support Node TOS Type of Service. PSD Persistence Storage Device.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoPsdClientMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoPsdClientMIBNotifs = _CiscoPsdClientMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 0)
)
_CiscoPsdClientMIBObjects_ObjectIdentity = ObjectIdentity
ciscoPsdClientMIBObjects = _CiscoPsdClientMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 1)
)
_CiscoPsdClientStatistics_ObjectIdentity = ObjectIdentity
ciscoPsdClientStatistics = _CiscoPsdClientStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 1, 1)
)
_CPsdClientDSWriteReq_Type = Counter32
_CPsdClientDSWriteReq_Object = MibScalar
cPsdClientDSWriteReq = _CPsdClientDSWriteReq_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 1, 1, 1),
    _CPsdClientDSWriteReq_Type()
)
cPsdClientDSWriteReq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPsdClientDSWriteReq.setStatus("current")
if mibBuilder.loadTexts:
    cPsdClientDSWriteReq.setDescription("The number of Data Record Transfer request (for write) messages sent to the PSD server. This counter is incremented when the FIFO write request is sent to the PSD server from the client.")
_CPsdClientDSReadReq_Type = Counter32
_CPsdClientDSReadReq_Object = MibScalar
cPsdClientDSReadReq = _CPsdClientDSReadReq_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 1, 1, 2),
    _CPsdClientDSReadReq_Type()
)
cPsdClientDSReadReq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPsdClientDSReadReq.setStatus("current")
if mibBuilder.loadTexts:
    cPsdClientDSReadReq.setDescription("The number of Data Record Transfer request (for read) messages sent to PSD server. This counter is incremented when the FIFO read request message is sent to PSD server.")
_CPsdClientDSRdWrRetrans_Type = Counter32
_CPsdClientDSRdWrRetrans_Object = MibScalar
cPsdClientDSRdWrRetrans = _CPsdClientDSRdWrRetrans_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 1, 1, 3),
    _CPsdClientDSRdWrRetrans_Type()
)
cPsdClientDSRdWrRetrans.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPsdClientDSRdWrRetrans.setStatus("current")
if mibBuilder.loadTexts:
    cPsdClientDSRdWrRetrans.setDescription("The number of Data Record Transfer Request (retransmission) messages sent to the PSD server. The PSD does not differentiate between a retransmission and original request. So, this counter together with the above two counters cPsdClientDSReadReq/ cPsdClientDSWriteReq can be used to tally the number of messages received by the PSD client. This counter is incremented when the FIFO read/write retransmission messages are sent to PSD server.")
_CPsdClientDSDiskFullTrans_Type = Counter32
_CPsdClientDSDiskFullTrans_Object = MibScalar
cPsdClientDSDiskFullTrans = _CPsdClientDSDiskFullTrans_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 1, 1, 4),
    _CPsdClientDSDiskFullTrans_Type()
)
cPsdClientDSDiskFullTrans.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPsdClientDSDiskFullTrans.setStatus("current")
if mibBuilder.loadTexts:
    cPsdClientDSDiskFullTrans.setDescription("The number of state transitions made by the PSD from state 'disk available' to 'disk full'. This counter is incremented when client receives the disk full indication from PSD server.")
_CiscoPsdClientNotifMgmt_ObjectIdentity = ObjectIdentity
ciscoPsdClientNotifMgmt = _CiscoPsdClientNotifMgmt_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 1, 2)
)


class _CPsdClientNotifEnable_Type(TruthValue):
    """Custom type cPsdClientNotifEnable based on TruthValue"""
    defaultValue = 2


_CPsdClientNotifEnable_Type.__name__ = "TruthValue"
_CPsdClientNotifEnable_Object = MibScalar
cPsdClientNotifEnable = _CPsdClientNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 1, 2, 1),
    _CPsdClientNotifEnable_Type()
)
cPsdClientNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cPsdClientNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cPsdClientNotifEnable.setDescription("This object specifies whether the agent should generate the notifications defined in this MIB module. If the value of this object is 'true' it enables the device to generate the notifications. If the value of this object is 'false' it disables the device from generating the notifications.")
_CiscoPsdClientConfigurations_ObjectIdentity = ObjectIdentity
ciscoPsdClientConfigurations = _CiscoPsdClientConfigurations_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 1, 3)
)
_CPsdClientDSTable_Object = MibTable
cPsdClientDSTable = _CPsdClientDSTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cPsdClientDSTable.setStatus("current")
if mibBuilder.loadTexts:
    cPsdClientDSTable.setDescription("A table consisting of entries for data-store(DS) and auto-retrieval configurations. In order to minimize the performance/memory impact on the PSD client, as well as not to overwhelm the CG with both live CDRs and retrieved CDRs, the maximum retrieval rate from PSD server to GGSN is limited and can be configured by the user.")
_CPsdClientDSEntry_Object = MibTableRow
cPsdClientDSEntry = _CPsdClientDSEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 1, 3, 1, 1)
)
cPsdClientDSEntry.setIndexNames(
    (0, "CISCO-PSD-CLIENT-MIB", "cPsdClientDSName"),
)
if mibBuilder.loadTexts:
    cPsdClientDSEntry.setStatus("current")
if mibBuilder.loadTexts:
    cPsdClientDSEntry.setDescription("Each entry contains the configuration for auto-retrieval and also maximum retrieval value if auto-retrieval is enabled.")


class _CPsdClientDSName_Type(SnmpAdminString):
    """Custom type cPsdClientDSName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CPsdClientDSName_Type.__name__ = "SnmpAdminString"
_CPsdClientDSName_Object = MibTableColumn
cPsdClientDSName = _CPsdClientDSName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 1, 3, 1, 1, 1),
    _CPsdClientDSName_Type()
)
cPsdClientDSName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPsdClientDSName.setStatus("current")
if mibBuilder.loadTexts:
    cPsdClientDSName.setDescription("This object contains the name of the configured data-store")


class _CPsdClientDSAutoRetrieve_Type(TruthValue):
    """Custom type cPsdClientDSAutoRetrieve based on TruthValue"""
    defaultValue = 2


_CPsdClientDSAutoRetrieve_Type.__name__ = "TruthValue"
_CPsdClientDSAutoRetrieve_Object = MibTableColumn
cPsdClientDSAutoRetrieve = _CPsdClientDSAutoRetrieve_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 1, 3, 1, 1, 2),
    _CPsdClientDSAutoRetrieve_Type()
)
cPsdClientDSAutoRetrieve.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cPsdClientDSAutoRetrieve.setStatus("current")
if mibBuilder.loadTexts:
    cPsdClientDSAutoRetrieve.setDescription("This object is used to enable/disable the CDR auto-retrieval functionality. If value of this object is set to 'true', auto-retrieval is enabled. If value of this object is set to 'false', auto-retrieval is disabled.")


class _CPsdClientDSMaxRetrieve_Type(Integer32):
    """Custom type cPsdClientDSMaxRetrieve based on Integer32"""
    defaultValue = 60

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 6000),
    )


_CPsdClientDSMaxRetrieve_Type.__name__ = "Integer32"
_CPsdClientDSMaxRetrieve_Object = MibTableColumn
cPsdClientDSMaxRetrieve = _CPsdClientDSMaxRetrieve_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 1, 3, 1, 1, 3),
    _CPsdClientDSMaxRetrieve_Type()
)
cPsdClientDSMaxRetrieve.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cPsdClientDSMaxRetrieve.setStatus("current")
if mibBuilder.loadTexts:
    cPsdClientDSMaxRetrieve.setUnits("messages/minute")
if mibBuilder.loadTexts:
    cPsdClientDSMaxRetrieve.setDescription("This object used to specify the maximum retrieval value, when auto retrieve is enabled, i.e when the value of the corresponding instance of cPsdClientDSAutoRetrieve is set to 'true'.")
_CPsdClientDSRowStatus_Type = RowStatus
_CPsdClientDSRowStatus_Object = MibTableColumn
cPsdClientDSRowStatus = _CPsdClientDSRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 1, 3, 1, 1, 4),
    _CPsdClientDSRowStatus_Type()
)
cPsdClientDSRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cPsdClientDSRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cPsdClientDSRowStatus.setDescription("The status of this conceptual row. This object is used to create a row or delete a existing row in a table.")
_CPsdClientDSServerTable_Object = MibTable
cPsdClientDSServerTable = _CPsdClientDSServerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cPsdClientDSServerTable.setStatus("current")
if mibBuilder.loadTexts:
    cPsdClientDSServerTable.setDescription("The table contains the list of the PSD servers used to write/retrieve the CDRs.")
_CPsdClientDSServerEntry_Object = MibTableRow
cPsdClientDSServerEntry = _CPsdClientDSServerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 1, 3, 2, 1)
)
cPsdClientDSServerEntry.setIndexNames(
    (0, "CISCO-PSD-CLIENT-MIB", "cPsdClientDSName"),
    (0, "CISCO-PSD-CLIENT-MIB", "cPsdClientDSServerAddressType"),
    (0, "CISCO-PSD-CLIENT-MIB", "cPsdClientDSServerAddress"),
)
if mibBuilder.loadTexts:
    cPsdClientDSServerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cPsdClientDSServerEntry.setDescription("This entry contains a description of the PSD server.")
_CPsdClientDSServerAddressType_Type = InetAddressType
_CPsdClientDSServerAddressType_Object = MibTableColumn
cPsdClientDSServerAddressType = _CPsdClientDSServerAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 1, 3, 2, 1, 1),
    _CPsdClientDSServerAddressType_Type()
)
cPsdClientDSServerAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPsdClientDSServerAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cPsdClientDSServerAddressType.setDescription("This object indicates the type of Internet address of the PSD server.")


class _CPsdClientDSServerAddress_Type(InetAddress):
    """Custom type cPsdClientDSServerAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 20),
    )


_CPsdClientDSServerAddress_Type.__name__ = "InetAddress"
_CPsdClientDSServerAddress_Object = MibTableColumn
cPsdClientDSServerAddress = _CPsdClientDSServerAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 1, 3, 2, 1, 2),
    _CPsdClientDSServerAddress_Type()
)
cPsdClientDSServerAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPsdClientDSServerAddress.setStatus("current")
if mibBuilder.loadTexts:
    cPsdClientDSServerAddress.setDescription("The object specifies the Internet address of the PSD server. The type of address of an instance of this object is determined by the value of the corresponding instance of cPsdClientDSServerAddressType.")
_CPsdClientDSRetrieveOnly_Type = TruthValue
_CPsdClientDSRetrieveOnly_Object = MibTableColumn
cPsdClientDSRetrieveOnly = _CPsdClientDSRetrieveOnly_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 1, 3, 2, 1, 3),
    _CPsdClientDSRetrieveOnly_Type()
)
cPsdClientDSRetrieveOnly.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cPsdClientDSRetrieveOnly.setStatus("current")
if mibBuilder.loadTexts:
    cPsdClientDSRetrieveOnly.setDescription("The object represents that, the PSD server can be configured either as write/retrievable or as retrievable only. If the value of this object is set to 'true', the PSD server (the value of the corresponding instance of cPsdClientDSServerAddress) shall not be used for writing the CDRs. If the value of this object is set to 'false', the PSD server (the value of the corresponding instance of cPsdClientDSServerAddress) shall be used for writing the CDRs as well as retrieving the CDRs.")
_CPsdClientDSServerRowStatus_Type = RowStatus
_CPsdClientDSServerRowStatus_Object = MibTableColumn
cPsdClientDSServerRowStatus = _CPsdClientDSServerRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 1, 3, 2, 1, 4),
    _CPsdClientDSServerRowStatus_Type()
)
cPsdClientDSServerRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cPsdClientDSServerRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cPsdClientDSServerRowStatus.setDescription("The status of this conceptual row. This object will create a row or delete a existing row in a table.")
_CiscoPsdClientNotifInfo_ObjectIdentity = ObjectIdentity
ciscoPsdClientNotifInfo = _CiscoPsdClientNotifInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 1, 4)
)
_CPsdClientNotifDSServerAddrType_Type = InetAddressType
_CPsdClientNotifDSServerAddrType_Object = MibScalar
cPsdClientNotifDSServerAddrType = _CPsdClientNotifDSServerAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 1, 4, 1),
    _CPsdClientNotifDSServerAddrType_Type()
)
cPsdClientNotifDSServerAddrType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cPsdClientNotifDSServerAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cPsdClientNotifDSServerAddrType.setDescription("This object indicates the type of Internet address of the Data-Store server.")
_CPsdClientNotifDSServerAddress_Type = InetAddress
_CPsdClientNotifDSServerAddress_Object = MibScalar
cPsdClientNotifDSServerAddress = _CPsdClientNotifDSServerAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 1, 4, 2),
    _CPsdClientNotifDSServerAddress_Type()
)
cPsdClientNotifDSServerAddress.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cPsdClientNotifDSServerAddress.setStatus("current")
if mibBuilder.loadTexts:
    cPsdClientNotifDSServerAddress.setDescription("This object specifies the Internet address of the Data-Store server . The type of address of an instance of this object is determined by the value of cPsdClientNotifDSServerAddrType.")
_CiscoPsdClientMIBConform_ObjectIdentity = ObjectIdentity
ciscoPsdClientMIBConform = _CiscoPsdClientMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 2)
)
_CPsdClientMIBCompliances_ObjectIdentity = ObjectIdentity
cPsdClientMIBCompliances = _CPsdClientMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 2, 1)
)
_CPsdClientMIBGroups_ObjectIdentity = ObjectIdentity
cPsdClientMIBGroups = _CPsdClientMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 2, 2)
)

# Managed Objects groups

cPsdClientMIBStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 2, 2, 1)
)
cPsdClientMIBStatisticsGroup.setObjects(
      *(("CISCO-PSD-CLIENT-MIB", "cPsdClientDSWriteReq"),
        ("CISCO-PSD-CLIENT-MIB", "cPsdClientDSReadReq"),
        ("CISCO-PSD-CLIENT-MIB", "cPsdClientDSRdWrRetrans"),
        ("CISCO-PSD-CLIENT-MIB", "cPsdClientDSDiskFullTrans"))
)
if mibBuilder.loadTexts:
    cPsdClientMIBStatisticsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cPsdClientMIBStatisticsGroup.setDescription("A collection of objects providing Data Store related statistics.")

cPsdClientMIBConfigurationsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 2, 2, 2)
)
cPsdClientMIBConfigurationsGroup.setObjects(
      *(("CISCO-PSD-CLIENT-MIB", "cPsdClientDSRowStatus"),
        ("CISCO-PSD-CLIENT-MIB", "cPsdClientDSAutoRetrieve"),
        ("CISCO-PSD-CLIENT-MIB", "cPsdClientDSMaxRetrieve"),
        ("CISCO-PSD-CLIENT-MIB", "cPsdClientDSServerRowStatus"),
        ("CISCO-PSD-CLIENT-MIB", "cPsdClientDSRetrieveOnly"))
)
if mibBuilder.loadTexts:
    cPsdClientMIBConfigurationsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cPsdClientMIBConfigurationsGroup.setDescription("A collection of objects providing Data Store related configurations.")

cPsdClientMIBNotifInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 2, 2, 4)
)
cPsdClientMIBNotifInfoGroup.setObjects(
      *(("CISCO-PSD-CLIENT-MIB", "cPsdClientNotifDSServerAddrType"),
        ("CISCO-PSD-CLIENT-MIB", "cPsdClientNotifDSServerAddress"))
)
if mibBuilder.loadTexts:
    cPsdClientMIBNotifInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cPsdClientMIBNotifInfoGroup.setDescription("A collection of notification info objects on PSD.")

cPsdClientMIBNotifMgmtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 2, 2, 5)
)
cPsdClientMIBNotifMgmtGroup.setObjects(
    ("CISCO-PSD-CLIENT-MIB", "cPsdClientNotifEnable")
)
if mibBuilder.loadTexts:
    cPsdClientMIBNotifMgmtGroup.setStatus("current")
if mibBuilder.loadTexts:
    cPsdClientMIBNotifMgmtGroup.setDescription("A collection of objects related with notification management on PSD.")


# Notification objects

cPsdClientDownNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 0, 1)
)
cPsdClientDownNotif.setObjects(
      *(("CISCO-PSD-CLIENT-MIB", "cPsdClientNotifDSServerAddrType"),
        ("CISCO-PSD-CLIENT-MIB", "cPsdClientNotifDSServerAddress"))
)
if mibBuilder.loadTexts:
    cPsdClientDownNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cPsdClientDownNotif.setDescription("A notification of this type is generated when the PSD server goes DOWN. If the PSD client was in write/retrieving state, then that operation shall be be stopped.")

cPsdClientUpNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 0, 2)
)
cPsdClientUpNotif.setObjects(
      *(("CISCO-PSD-CLIENT-MIB", "cPsdClientNotifDSServerAddrType"),
        ("CISCO-PSD-CLIENT-MIB", "cPsdClientNotifDSServerAddress"))
)
if mibBuilder.loadTexts:
    cPsdClientUpNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cPsdClientUpNotif.setDescription("A notification of this type is generated when the PSD server comes UP. A GTP' path will be created fulfilling all the specific requirements of the PSD interface.")

cPsdClientDiskFullNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 0, 3)
)
cPsdClientDiskFullNotif.setObjects(
      *(("CISCO-PSD-CLIENT-MIB", "cPsdClientNotifDSServerAddrType"),
        ("CISCO-PSD-CLIENT-MIB", "cPsdClientNotifDSServerAddress"))
)
if mibBuilder.loadTexts:
    cPsdClientDiskFullNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cPsdClientDiskFullNotif.setDescription("A notification of this type is generated when the PSD server's disk become full. If the disk of writable PSD server becomes full, the client shall not be able to write any CDR into the server. It shall then behave as a retrieve only PSD server.")


# Notifications groups

cPsdClientMIBNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 2, 2, 3)
)
cPsdClientMIBNotifGroup.setObjects(
      *(("CISCO-PSD-CLIENT-MIB", "cPsdClientDownNotif"),
        ("CISCO-PSD-CLIENT-MIB", "cPsdClientUpNotif"),
        ("CISCO-PSD-CLIENT-MIB", "cPsdClientDiskFullNotif"))
)
if mibBuilder.loadTexts:
    cPsdClientMIBNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cPsdClientMIBNotifGroup.setDescription("A collection of Notifications.")


# Agent capabilities


# Module compliance

cPsdClientMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 495, 2, 1, 1)
)
cPsdClientMIBCompliance.setObjects(
      *(("CISCO-PSD-CLIENT-MIB", "cPsdClientMIBStatisticsGroup"),
        ("CISCO-PSD-CLIENT-MIB", "cPsdClientMIBConfigurationsGroup"),
        ("CISCO-PSD-CLIENT-MIB", "cPsdClientMIBNotifGroup"),
        ("CISCO-PSD-CLIENT-MIB", "cPsdClientMIBNotifInfoGroup"),
        ("CISCO-PSD-CLIENT-MIB", "cPsdClientMIBNotifMgmtGroup"))
)
if mibBuilder.loadTexts:
    cPsdClientMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cPsdClientMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO PSD CLIENT MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-PSD-CLIENT-MIB",
    **{"ciscoPsdClientMIB": ciscoPsdClientMIB,
       "ciscoPsdClientMIBNotifs": ciscoPsdClientMIBNotifs,
       "cPsdClientDownNotif": cPsdClientDownNotif,
       "cPsdClientUpNotif": cPsdClientUpNotif,
       "cPsdClientDiskFullNotif": cPsdClientDiskFullNotif,
       "ciscoPsdClientMIBObjects": ciscoPsdClientMIBObjects,
       "ciscoPsdClientStatistics": ciscoPsdClientStatistics,
       "cPsdClientDSWriteReq": cPsdClientDSWriteReq,
       "cPsdClientDSReadReq": cPsdClientDSReadReq,
       "cPsdClientDSRdWrRetrans": cPsdClientDSRdWrRetrans,
       "cPsdClientDSDiskFullTrans": cPsdClientDSDiskFullTrans,
       "ciscoPsdClientNotifMgmt": ciscoPsdClientNotifMgmt,
       "cPsdClientNotifEnable": cPsdClientNotifEnable,
       "ciscoPsdClientConfigurations": ciscoPsdClientConfigurations,
       "cPsdClientDSTable": cPsdClientDSTable,
       "cPsdClientDSEntry": cPsdClientDSEntry,
       "cPsdClientDSName": cPsdClientDSName,
       "cPsdClientDSAutoRetrieve": cPsdClientDSAutoRetrieve,
       "cPsdClientDSMaxRetrieve": cPsdClientDSMaxRetrieve,
       "cPsdClientDSRowStatus": cPsdClientDSRowStatus,
       "cPsdClientDSServerTable": cPsdClientDSServerTable,
       "cPsdClientDSServerEntry": cPsdClientDSServerEntry,
       "cPsdClientDSServerAddressType": cPsdClientDSServerAddressType,
       "cPsdClientDSServerAddress": cPsdClientDSServerAddress,
       "cPsdClientDSRetrieveOnly": cPsdClientDSRetrieveOnly,
       "cPsdClientDSServerRowStatus": cPsdClientDSServerRowStatus,
       "ciscoPsdClientNotifInfo": ciscoPsdClientNotifInfo,
       "cPsdClientNotifDSServerAddrType": cPsdClientNotifDSServerAddrType,
       "cPsdClientNotifDSServerAddress": cPsdClientNotifDSServerAddress,
       "ciscoPsdClientMIBConform": ciscoPsdClientMIBConform,
       "cPsdClientMIBCompliances": cPsdClientMIBCompliances,
       "cPsdClientMIBCompliance": cPsdClientMIBCompliance,
       "cPsdClientMIBGroups": cPsdClientMIBGroups,
       "cPsdClientMIBStatisticsGroup": cPsdClientMIBStatisticsGroup,
       "cPsdClientMIBConfigurationsGroup": cPsdClientMIBConfigurationsGroup,
       "cPsdClientMIBNotifGroup": cPsdClientMIBNotifGroup,
       "cPsdClientMIBNotifInfoGroup": cPsdClientMIBNotifInfoGroup,
       "cPsdClientMIBNotifMgmtGroup": cPsdClientMIBNotifMgmtGroup}
)
