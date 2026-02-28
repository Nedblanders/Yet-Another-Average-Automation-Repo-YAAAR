# SNMP MIB module (CISCO-SERVICE-CONTROL-RDR-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SERVICE-CONTROL-RDR-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:02:49 2026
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

(entPhysicalIndex,
 entPhysicalName) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex",
    "entPhysicalName")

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
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoServiceControlRdrMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 637)
)
if mibBuilder.loadTexts:
    ciscoServiceControlRdrMIB.setRevisions(
        ("2007-08-14 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoServiceControlRdrMIB.setLastUpdated("200708140000Z")
if mibBuilder.loadTexts:
    ciscoServiceControlRdrMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoServiceControlRdrMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-excelsior-dev@cisco.com")
if mibBuilder.loadTexts:
    ciscoServiceControlRdrMIB.setDescription("This MIB module defines objects describing statistics and configuration relating to the Raw Data Record Formatter running on a service control entity. The Raw Data Record (RDR) formatter is a component implemented by the service control entity that gathers raw data records produced by the entity and delivers them to external entities as reports. The external entities are called RDR destinations or RDR collectors. The RDR formatter can be configured to send reports to one or multiple destinations. RDR formatter can group RDRs into potentially four categories. RDR mapping to the categories is done by the client application or the user and reflects different logical destinations or purposes. For example the application may map Quota related RDRs to category 1, and Transaction related RDRs to category 2. The user can configure these categories to different destinations and assign them with different priorities. Each category has a separate queue for forwarding the RDRs and has seperate counters for gathering of statistics (sent, dropped, queued etc.). An RDR can belong to any one of the category as chosen by the user or client application. The RDR formatter supports multiple destinations identified by IP address and a port number. Each destination is assigned with a priority for each of the categories. Priority is a number in the range of 1-100, with 100 being the highest priority. The priorities are effective only when the formatter is in forwarding mode 'Redundancy' and are configured during destination configuration (while assigning the destination with categories). For example we have destination A configured with category 1 which is configured with priority 100, destination B configured with category 1 and priority 80 and destination C with category 1 and priority 90. When in redundancy mode the formatter will set the active destination for a category to be the destination with the highest priority. For category 1 the active destination will be A. If destination A goes down then the next destination selected by the formatter as active is destination C.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoSCRdrMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoSCRdrMIBNotifs = _CiscoSCRdrMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 0)
)
_CiscoSCRdrMIBObjects_ObjectIdentity = ObjectIdentity
ciscoSCRdrMIBObjects = _CiscoSCRdrMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1)
)
_CscRdrFormatterTable_Object = MibTable
cscRdrFormatterTable = _CscRdrFormatterTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 1)
)
if mibBuilder.loadTexts:
    cscRdrFormatterTable.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrFormatterTable.setDescription("This table lists the operational information and aggregated statistics for the RDR formatter of a service control entity.")
_CscRdrFormatterEntry_Object = MibTableRow
cscRdrFormatterEntry = _CscRdrFormatterEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 1, 1)
)
cscRdrFormatterEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cscRdrFormatterEntry.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrFormatterEntry.setDescription("This entry contains the operational data and global counters for the RDR formatter associated with the service control entity identified by its assigned entPhysicalIndex. An entry exists for each corresponding row in the entPhysicalTable having one of the following values assigned to entPhysicalVendorType: - cevChassisSCE2000 - cevChassisSCE1000 - cevNmeApaModule.")
_CscRdrFormatterEnable_Type = TruthValue
_CscRdrFormatterEnable_Object = MibTableColumn
cscRdrFormatterEnable = _CscRdrFormatterEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 1, 1, 1),
    _CscRdrFormatterEnable_Type()
)
cscRdrFormatterEnable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscRdrFormatterEnable.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrFormatterEnable.setDescription("This object specifies whether the RDR formatter is enabled or disabled. When the RDR formatter is enabled, it sends the records it gets from the traffic processors to the RDR destination as defined in the cscRdrDestTable.")
_CscRdrFormatterNumSentReports_Type = Counter32
_CscRdrFormatterNumSentReports_Object = MibTableColumn
cscRdrFormatterNumSentReports = _CscRdrFormatterNumSentReports_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 1, 1, 2),
    _CscRdrFormatterNumSentReports_Type()
)
cscRdrFormatterNumSentReports.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscRdrFormatterNumSentReports.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrFormatterNumSentReports.setUnits("reports")
if mibBuilder.loadTexts:
    cscRdrFormatterNumSentReports.setDescription("This object indicates the number of reports sent by the RDR formatter. Discontinuities in the value of this counter can occur at disabling/enabling of the RDR formatter, and at other times as indicated by the value of cscRdrCounterDiscontinuityTime.")
_CscRdrFormatterNumDiscardedReports_Type = Counter32
_CscRdrFormatterNumDiscardedReports_Object = MibTableColumn
cscRdrFormatterNumDiscardedReports = _CscRdrFormatterNumDiscardedReports_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 1, 1, 3),
    _CscRdrFormatterNumDiscardedReports_Type()
)
cscRdrFormatterNumDiscardedReports.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscRdrFormatterNumDiscardedReports.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrFormatterNumDiscardedReports.setUnits("reports")
if mibBuilder.loadTexts:
    cscRdrFormatterNumDiscardedReports.setDescription("This object indicates the number of reports discarded by the RDR formatter due to insufficient resources or unavailibility of the destination. Discontinuities in the value of this counter can occur at disabling/enabling of the RDR formatter, and at other times as indicated by the value of cscRdrCounterDiscontinuityTime.")
_CscRdrFormatterReportRate_Type = Gauge32
_CscRdrFormatterReportRate_Object = MibTableColumn
cscRdrFormatterReportRate = _CscRdrFormatterReportRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 1, 1, 4),
    _CscRdrFormatterReportRate_Type()
)
cscRdrFormatterReportRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscRdrFormatterReportRate.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrFormatterReportRate.setUnits("reports per second")
if mibBuilder.loadTexts:
    cscRdrFormatterReportRate.setDescription("This object indicates the rate at which the RDR formatter is currently sending reports to all of the destinations.")
_CscRdrFormatterReportRatePeak_Type = Gauge32
_CscRdrFormatterReportRatePeak_Object = MibTableColumn
cscRdrFormatterReportRatePeak = _CscRdrFormatterReportRatePeak_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 1, 1, 5),
    _CscRdrFormatterReportRatePeak_Type()
)
cscRdrFormatterReportRatePeak.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscRdrFormatterReportRatePeak.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrFormatterReportRatePeak.setUnits("reports per second")
if mibBuilder.loadTexts:
    cscRdrFormatterReportRatePeak.setDescription("This object indicates the maximum rate at which the RDR formatter sent reports to all of the destinations since sysUpTime, if cscRdrCounterDiscontinuityTime is zero. If cscRdrCounterDiscontinuityTime has a non zero value, the maximum rate is determined from this value.")
_CscRdrFormatterReportRatePeakTime_Type = TimeTicks
_CscRdrFormatterReportRatePeakTime_Object = MibTableColumn
cscRdrFormatterReportRatePeakTime = _CscRdrFormatterReportRatePeakTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 1, 1, 6),
    _CscRdrFormatterReportRatePeakTime_Type()
)
cscRdrFormatterReportRatePeakTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscRdrFormatterReportRatePeakTime.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrFormatterReportRatePeakTime.setDescription("This object indicates the time elapsed since the cscRdrFormatterReportRatePeak value occured.")


class _CscRdrFormatterProtocol_Type(Integer32):
    """Custom type cscRdrFormatterProtocol based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("rdrv1", 2),
          ("netflowV9", 3))
    )


_CscRdrFormatterProtocol_Type.__name__ = "Integer32"
_CscRdrFormatterProtocol_Object = MibTableColumn
cscRdrFormatterProtocol = _CscRdrFormatterProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 1, 1, 7),
    _CscRdrFormatterProtocol_Type()
)
cscRdrFormatterProtocol.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cscRdrFormatterProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrFormatterProtocol.setDescription("This object specifies the RDR protocol currently used by the RDR formatter. 'other' : The RDR formatter is using a protocol not recognized by this revision of the MIB. 'rdrv1' : RDR protocol version 1 'netflowV9' : NetFlow ver 9")


class _CscRdrFormatterForwardingMode_Type(Integer32):
    """Custom type cscRdrFormatterForwardingMode based on Integer32"""
    defaultValue = 2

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
        *(("other", 1),
          ("redundancy", 2),
          ("simpleLoadBalancing", 3),
          ("multicast", 4))
    )


_CscRdrFormatterForwardingMode_Type.__name__ = "Integer32"
_CscRdrFormatterForwardingMode_Object = MibTableColumn
cscRdrFormatterForwardingMode = _CscRdrFormatterForwardingMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 1, 1, 8),
    _CscRdrFormatterForwardingMode_Type()
)
cscRdrFormatterForwardingMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cscRdrFormatterForwardingMode.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrFormatterForwardingMode.setDescription("This object specifies the mode by which the RDR formatter sends the reports to its destinations. 'other' : The RDR formatter is using a protocol not recognized by this revision of the MIB. 'redundancy' : The reports are sent to the primary (active destination) and all of the other destinations are in standby. 'simpleLoadBalancing' : The reports are sent to one destination at a time in a round robin manner. 'multicast' : The reports are sent to all of the destinations.")
_CscRdrDestTable_Object = MibTable
cscRdrDestTable = _CscRdrDestTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 2)
)
if mibBuilder.loadTexts:
    cscRdrDestTable.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrDestTable.setDescription("This table lists the addresses of the configured RDR destination servers and the corresponding connection status for each destination. The RDR formatter sends reports to one or more configured destinations that have a connection to the RDR formatter. This table also shows the current connection status of each destination.")
_CscRdrDestEntry_Object = MibTableRow
cscRdrDestEntry = _CscRdrDestEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 2, 1)
)
cscRdrDestEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrDestIndex"),
)
if mibBuilder.loadTexts:
    cscRdrDestEntry.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrDestEntry.setDescription("This entry contains the operational data and global counters for a connection between the RDR formatter destination and the RDR formatter associated with the service control entity identified by its assigned entPhysicalIndex. An entry exists for each corresponding row in the entPhysicalTable having one of the following values assigned to entPhysicalVendorType: - cevChassisSCE2000 - cevChassisSCE1000 - cevNmeApaModule. Each connection between RDR formatter and RDR destination is uniquely identified by 'cscRdrDestIndex'.")


class _CscRdrDestIndex_Type(Unsigned32):
    """Custom type cscRdrDestIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CscRdrDestIndex_Type.__name__ = "Unsigned32"
_CscRdrDestIndex_Object = MibTableColumn
cscRdrDestIndex = _CscRdrDestIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 2, 1, 1),
    _CscRdrDestIndex_Type()
)
cscRdrDestIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cscRdrDestIndex.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrDestIndex.setDescription("A monotonically increasing integer for the sole purpose of indexing RDR destinations. When it reaches the maximum value the agent flushes the table and wraps the value back to 1.")
_CscRdrDestInetAddressType_Type = InetAddressType
_CscRdrDestInetAddressType_Object = MibTableColumn
cscRdrDestInetAddressType = _CscRdrDestInetAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 2, 1, 2),
    _CscRdrDestInetAddressType_Type()
)
cscRdrDestInetAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscRdrDestInetAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrDestInetAddressType.setDescription("This object indicates the type of Internet address by which the RDR destination server is reachable.")
_CscRdrDestInetAddress_Type = InetAddress
_CscRdrDestInetAddress_Object = MibTableColumn
cscRdrDestInetAddress = _CscRdrDestInetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 2, 1, 3),
    _CscRdrDestInetAddress_Type()
)
cscRdrDestInetAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscRdrDestInetAddress.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrDestInetAddress.setDescription("This object indicates the RDR destination server IP Address.")
_CscRdrDestPort_Type = InetPortNumber
_CscRdrDestPort_Object = MibTableColumn
cscRdrDestPort = _CscRdrDestPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 2, 1, 4),
    _CscRdrDestPort_Type()
)
cscRdrDestPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscRdrDestPort.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrDestPort.setDescription("This object indicates the port on which the RDR destination server listens.")


class _CscRdrDestPriority_Type(Integer32):
    """Custom type cscRdrDestPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CscRdrDestPriority_Type.__name__ = "Integer32"
_CscRdrDestPriority_Object = MibTableColumn
cscRdrDestPriority = _CscRdrDestPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 2, 1, 5),
    _CscRdrDestPriority_Type()
)
cscRdrDestPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscRdrDestPriority.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrDestPriority.setDescription("This object indicates the priority given to the RDR destination server. The RDR formatter determines the priority of a destination by the value of entPhysicalIndex and the RDR category of the destination. RDR formatter assigns the highest priority to the destination which has the same value of entPhysicalIndex and RDR category as that of the RDR formatter. The RDR formatter activates the destination server which is reachable and with the highest priority.")


class _CscRdrDestStatus_Type(Integer32):
    """Custom type cscRdrDestStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("active", 2),
          ("standby", 3))
    )


_CscRdrDestStatus_Type.__name__ = "Integer32"
_CscRdrDestStatus_Object = MibTableColumn
cscRdrDestStatus = _CscRdrDestStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 2, 1, 6),
    _CscRdrDestStatus_Type()
)
cscRdrDestStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscRdrDestStatus.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrDestStatus.setDescription("This object indicates the status of this RDR destination. 'other' : None of the following. 'active' : The reports are sent to this destination. 'standby': This destination is a backup. Only one RDR destination can be 'active' if the cscRdrFormatterForwardingMode is set to either 'redundancy' or 'simpleLoadBalancing'. Multiple RDR destinations can be in 'active' state when cscRdrFormatterForwardingMode is set to 'multicast'.")


class _CscRdrDestConnectionStatus_Type(Integer32):
    """Custom type cscRdrDestConnectionStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("up", 2),
          ("down", 3))
    )


_CscRdrDestConnectionStatus_Type.__name__ = "Integer32"
_CscRdrDestConnectionStatus_Object = MibTableColumn
cscRdrDestConnectionStatus = _CscRdrDestConnectionStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 2, 1, 7),
    _CscRdrDestConnectionStatus_Type()
)
cscRdrDestConnectionStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscRdrDestConnectionStatus.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrDestConnectionStatus.setDescription("This object indicates the status of the connection between the RDR formatter and this destination. 'other' : The connection is in some unknown state. 'up' : The RDR formatter can reach this destination. 'down' : The RDR formatter cannot reach this destination.")
_CscRdrDestNumSentReports_Type = Counter32
_CscRdrDestNumSentReports_Object = MibTableColumn
cscRdrDestNumSentReports = _CscRdrDestNumSentReports_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 2, 1, 8),
    _CscRdrDestNumSentReports_Type()
)
cscRdrDestNumSentReports.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscRdrDestNumSentReports.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrDestNumSentReports.setUnits("reports")
if mibBuilder.loadTexts:
    cscRdrDestNumSentReports.setDescription("This object indicates the number of reports sent by the RDR formatter to this destination. Discontinuities in the value of this counter can occur at disabling/enabling of the RDR formatter, and at other times as indicated by the value of cscRdrCounterDiscontinuityTime.")
_CscRdrDestNumDiscardedReports_Type = Counter32
_CscRdrDestNumDiscardedReports_Object = MibTableColumn
cscRdrDestNumDiscardedReports = _CscRdrDestNumDiscardedReports_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 2, 1, 9),
    _CscRdrDestNumDiscardedReports_Type()
)
cscRdrDestNumDiscardedReports.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscRdrDestNumDiscardedReports.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrDestNumDiscardedReports.setDescription("This object indicates the number of reports dropped by the RDR formatter for this destination. Discontinuities in the value of this counter can occur at disabling/enabling of the RDR formatter, and at other times as indicated by the value of cscRdrCounterDiscontinuityTime.")
_CscRdrDestReportRate_Type = Gauge32
_CscRdrDestReportRate_Object = MibTableColumn
cscRdrDestReportRate = _CscRdrDestReportRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 2, 1, 10),
    _CscRdrDestReportRate_Type()
)
cscRdrDestReportRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscRdrDestReportRate.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrDestReportRate.setUnits("reports per second")
if mibBuilder.loadTexts:
    cscRdrDestReportRate.setDescription("This object indicates the rate at which the RDR formatter is currently sending reports to this destinations.")
_CscRdrCategoryTable_Object = MibTable
cscRdrCategoryTable = _CscRdrCategoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 3)
)
if mibBuilder.loadTexts:
    cscRdrCategoryTable.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrCategoryTable.setDescription("This table describes the operational values and aggregated statistics of the different categories of the RDR Formatter.")
_CscRdrCategoryEntry_Object = MibTableRow
cscRdrCategoryEntry = _CscRdrCategoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 3, 1)
)
cscRdrCategoryEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrCategoryIndex"),
)
if mibBuilder.loadTexts:
    cscRdrCategoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrCategoryEntry.setDescription("This entry contains the operational data and global counters for a category configured on a RDR formatter of a service control entity identified by the entPhysicalIndex in the ENTITY-MIB with the entPhysicalVendorType set to any of the following values: 'cevChassisSCE2000' 'cevChassisSCE1000' 'cevNmeApaModule'.")


class _CscRdrCategoryIndex_Type(Unsigned32):
    """Custom type cscRdrCategoryIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4),
    )


_CscRdrCategoryIndex_Type.__name__ = "Unsigned32"
_CscRdrCategoryIndex_Object = MibTableColumn
cscRdrCategoryIndex = _CscRdrCategoryIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 3, 1, 1),
    _CscRdrCategoryIndex_Type()
)
cscRdrCategoryIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cscRdrCategoryIndex.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrCategoryIndex.setDescription("This object indicates the category number, index to the table.")
_CscRdrCategoryID_Type = Unsigned32
_CscRdrCategoryID_Object = MibTableColumn
cscRdrCategoryID = _CscRdrCategoryID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 3, 1, 2),
    _CscRdrCategoryID_Type()
)
cscRdrCategoryID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscRdrCategoryID.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrCategoryID.setDescription("This object indicates the unique id assigned to this RDR category by the RDR formatter.")
_CscRdrCategoryName_Type = SnmpAdminString
_CscRdrCategoryName_Object = MibTableColumn
cscRdrCategoryName = _CscRdrCategoryName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 3, 1, 3),
    _CscRdrCategoryName_Type()
)
cscRdrCategoryName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscRdrCategoryName.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrCategoryName.setDescription("This object indicates the human readable name assigned to this RDR category by the RDR formatter. The client application provides the RDR formatter with the value of this object.")
_CscRdrCategoryNumSentReports_Type = Counter32
_CscRdrCategoryNumSentReports_Object = MibTableColumn
cscRdrCategoryNumSentReports = _CscRdrCategoryNumSentReports_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 3, 1, 4),
    _CscRdrCategoryNumSentReports_Type()
)
cscRdrCategoryNumSentReports.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscRdrCategoryNumSentReports.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrCategoryNumSentReports.setUnits("reports")
if mibBuilder.loadTexts:
    cscRdrCategoryNumSentReports.setDescription("This object indicates the number of RDR reports sent over this category. Discontinuities in the value of this counter can occur at disabling/enabling of the RDR formatter, and at other times as indicated by the value of cscRdrCounterDiscontinuityTime.")
_CscRdrCategoryNumDiscardedReports_Type = Counter32
_CscRdrCategoryNumDiscardedReports_Object = MibTableColumn
cscRdrCategoryNumDiscardedReports = _CscRdrCategoryNumDiscardedReports_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 3, 1, 5),
    _CscRdrCategoryNumDiscardedReports_Type()
)
cscRdrCategoryNumDiscardedReports.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscRdrCategoryNumDiscardedReports.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrCategoryNumDiscardedReports.setUnits("reports")
if mibBuilder.loadTexts:
    cscRdrCategoryNumDiscardedReports.setDescription("This object indicates the number of RDR reports dropped for this category. Discontinuities in the value of this counter can occur at disabling/enabling of the RDR formatter, and at other times as indicated by the value of cscRdrCounterDiscontinuityTime.")
_CscRdrCategoryReportRate_Type = Gauge32
_CscRdrCategoryReportRate_Object = MibTableColumn
cscRdrCategoryReportRate = _CscRdrCategoryReportRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 3, 1, 6),
    _CscRdrCategoryReportRate_Type()
)
cscRdrCategoryReportRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscRdrCategoryReportRate.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrCategoryReportRate.setUnits("reports per second")
if mibBuilder.loadTexts:
    cscRdrCategoryReportRate.setDescription("This object indicates the rate at which the RDR formatter is currently sending reports over this category.")
_CscRdrCategoryNumQueuedReports_Type = Gauge32
_CscRdrCategoryNumQueuedReports_Object = MibTableColumn
cscRdrCategoryNumQueuedReports = _CscRdrCategoryNumQueuedReports_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 3, 1, 7),
    _CscRdrCategoryNumQueuedReports_Type()
)
cscRdrCategoryNumQueuedReports.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscRdrCategoryNumQueuedReports.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrCategoryNumQueuedReports.setUnits("reports")
if mibBuilder.loadTexts:
    cscRdrCategoryNumQueuedReports.setDescription("This object indicates the number of pending RDR reports within this category.")
_CscRdrCategoryDestTable_Object = MibTable
cscRdrCategoryDestTable = _CscRdrCategoryDestTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 4)
)
if mibBuilder.loadTexts:
    cscRdrCategoryDestTable.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrCategoryDestTable.setDescription("This table lists the operational data for RDR destination servers for each RDR category for a service control entity.")
_CscRdrCategoryDestEntry_Object = MibTableRow
cscRdrCategoryDestEntry = _CscRdrCategoryDestEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 4, 1)
)
cscRdrCategoryDestEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrCategoryIndex"),
    (0, "CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrDestPort"),
    (0, "CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrDestInetAddress"),
)
if mibBuilder.loadTexts:
    cscRdrCategoryDestEntry.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrCategoryDestEntry.setDescription("This entry contains the operational data for a category of RDR formatter for a destination server of the service control entity identified by the entPhysicalIndex in the ENTITY-MIB with the entPhysicalVendorType set to any of the following values: 'cevChassisSCE2000' 'cevChassisSCE1000' 'cevNmeApaModule'.")


class _CscRdrCategoryDestPriority_Type(Integer32):
    """Custom type cscRdrCategoryDestPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CscRdrCategoryDestPriority_Type.__name__ = "Integer32"
_CscRdrCategoryDestPriority_Object = MibTableColumn
cscRdrCategoryDestPriority = _CscRdrCategoryDestPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 4, 1, 1),
    _CscRdrCategoryDestPriority_Type()
)
cscRdrCategoryDestPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscRdrCategoryDestPriority.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrCategoryDestPriority.setDescription("This object indicates the priority configured for this category on the RDR destination server. The priority is determined by entPhysicalIndex and the category of the destination server.")


class _CscRdrCategoryDestStatus_Type(Integer32):
    """Custom type cscRdrCategoryDestStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("active", 2),
          ("standby", 3))
    )


_CscRdrCategoryDestStatus_Type.__name__ = "Integer32"
_CscRdrCategoryDestStatus_Object = MibTableColumn
cscRdrCategoryDestStatus = _CscRdrCategoryDestStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 4, 1, 2),
    _CscRdrCategoryDestStatus_Type()
)
cscRdrCategoryDestStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscRdrCategoryDestStatus.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrCategoryDestStatus.setDescription("This object indicates the status of this RDR destination for this category. 'other' : None of the following. 'active' : The reports are sent to this destination. 'standby': This destination is a backup. Only one RDR destination can be 'active' if the cscRdrFormatterForwardingMode is set to either 'redundancy' or 'simpleLoadBalancing'. Multiple RDR destinations can be in 'active' state when cscRdrFormatterForwardingMode is set to 'multicast'.")
_CscRdrNotifsConfig_ObjectIdentity = ObjectIdentity
cscRdrNotifsConfig = _CscRdrNotifsConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 5)
)
_CscRdrReportsEnableNotifs_Type = TruthValue
_CscRdrReportsEnableNotifs_Object = MibScalar
cscRdrReportsEnableNotifs = _CscRdrReportsEnableNotifs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 5, 1),
    _CscRdrReportsEnableNotifs_Type()
)
cscRdrReportsEnableNotifs.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cscRdrReportsEnableNotifs.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrReportsEnableNotifs.setDescription("This object controls whether the system produces notifications defined in thi MIB. A 'false' value will prevent the notifications from being generated by this system.")
_CscRdrCounterDiscontinuityTime_Type = TimeStamp
_CscRdrCounterDiscontinuityTime_Object = MibScalar
cscRdrCounterDiscontinuityTime = _CscRdrCounterDiscontinuityTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 1, 6),
    _CscRdrCounterDiscontinuityTime_Type()
)
cscRdrCounterDiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscRdrCounterDiscontinuityTime.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrCounterDiscontinuityTime.setDescription("The value of service up time on the most recent occasion at which any one or more of the RDR counters suffered a discontinuity. If no such discontinuities have occurred since the last re-initialization of the local management subsystem, then this object contains a zero value.")
_CiscoSCRdrMIBConform_ObjectIdentity = ObjectIdentity
ciscoSCRdrMIBConform = _CiscoSCRdrMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 2)
)
_CscRdrMIBCompliances_ObjectIdentity = ObjectIdentity
cscRdrMIBCompliances = _CscRdrMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 2, 1)
)
_CscRdrMIBGroups_ObjectIdentity = ObjectIdentity
cscRdrMIBGroups = _CscRdrMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 2, 2)
)

# Managed Objects groups

cscRdrObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 2, 2, 1)
)
cscRdrObjectGroup.setObjects(
      *(("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrFormatterEnable"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrFormatterNumSentReports"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrFormatterNumDiscardedReports"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrFormatterReportRate"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrFormatterProtocol"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrFormatterForwardingMode"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrDestInetAddressType"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrDestInetAddress"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrDestPort"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrDestPriority"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrDestStatus"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrDestConnectionStatus"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrDestNumSentReports"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrDestNumDiscardedReports"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrDestReportRate"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrCategoryName"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrCategoryNumSentReports"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrCategoryNumDiscardedReports"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrCategoryReportRate"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrCategoryNumQueuedReports"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrCategoryDestPriority"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrCategoryDestStatus"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrFormatterReportRatePeak"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrFormatterReportRatePeakTime"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrCategoryID"))
)
if mibBuilder.loadTexts:
    cscRdrObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrObjectGroup.setDescription("This group of objects maintains informative data for RDRs.")

cscRdrNotifsControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 2, 2, 3)
)
cscRdrNotifsControlGroup.setObjects(
    ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrReportsEnableNotifs")
)
if mibBuilder.loadTexts:
    cscRdrNotifsControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrNotifsControlGroup.setDescription("This is a collection of objects to control the enable/disable state of notification generation.")

cscRdrCounterDiscontinuityGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 2, 2, 4)
)
cscRdrCounterDiscontinuityGroup.setObjects(
    ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrCounterDiscontinuityTime")
)
if mibBuilder.loadTexts:
    cscRdrCounterDiscontinuityGroup.setStatus("current")
if mibBuilder.loadTexts:
    cscRdrCounterDiscontinuityGroup.setDescription("A collection of objects providing information specific to RDR counter discontinuities.")


# Notification objects

cscRdrCategoryStoppedDiscardingReportsTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 0, 1)
)
cscRdrCategoryStoppedDiscardingReportsTrap.setObjects(
      *(("ENTITY-MIB", "entPhysicalName"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrCategoryID"))
)
if mibBuilder.loadTexts:
    cscRdrCategoryStoppedDiscardingReportsTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cscRdrCategoryStoppedDiscardingReportsTrap.setDescription("The system generates this notification to indicate that the system has recovered from congestion or unavailibility of the RDR collector identified by the value of cscRdrCategoryID and has stopped discarding reports being sent to this RDR collector.")

cscRdrCategoryDiscardingReportsTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 0, 2)
)
cscRdrCategoryDiscardingReportsTrap.setObjects(
      *(("ENTITY-MIB", "entPhysicalName"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrCategoryID"))
)
if mibBuilder.loadTexts:
    cscRdrCategoryDiscardingReportsTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cscRdrCategoryDiscardingReportsTrap.setDescription("The system generates this notification to indicate that the system has either encountered congestion or unavailibility of the RDR collector with the category identified by the value of cscRdrCategoryID and has started discarding reports destined to this collector. The value of cscRdrCategoryNumReportsDiscarded indicates the number of discarded reports.")

cscRdrNoActiveConnectionTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 0, 3)
)
cscRdrNoActiveConnectionTrap.setObjects(
    ("ENTITY-MIB", "entPhysicalName")
)
if mibBuilder.loadTexts:
    cscRdrNoActiveConnectionTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cscRdrNoActiveConnectionTrap.setDescription("The system generates this notification to indicate that there is no active connection between the RDR formatter and any collector.")

cscRdrConnectionStatusDownTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 0, 4)
)
cscRdrConnectionStatusDownTrap.setObjects(
      *(("ENTITY-MIB", "entPhysicalName"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrDestStatus"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrDestInetAddress"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrDestPort"))
)
if mibBuilder.loadTexts:
    cscRdrConnectionStatusDownTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cscRdrConnectionStatusDownTrap.setDescription("The system generates this notification to indicate that a connection to destination has transitioned to the 'down' state.")

cscRdrActiveConnectionTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 0, 5)
)
cscRdrActiveConnectionTrap.setObjects(
      *(("ENTITY-MIB", "entPhysicalName"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrDestInetAddress"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrDestPort"))
)
if mibBuilder.loadTexts:
    cscRdrActiveConnectionTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cscRdrActiveConnectionTrap.setDescription("The system generates this notification to indicate that a connection to the destination address cscRdrDestInetAddress has become active on TCP port cscRdrDestPort.")

cscRdrConnectionStatusUpTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 0, 6)
)
cscRdrConnectionStatusUpTrap.setObjects(
      *(("ENTITY-MIB", "entPhysicalName"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrDestStatus"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrDestInetAddress"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrDestPort"))
)
if mibBuilder.loadTexts:
    cscRdrConnectionStatusUpTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cscRdrConnectionStatusUpTrap.setDescription("The system generates this notification to indicate that a connection to the destination address cscRdrDestInetAddress has become transitioned to 'up' state on TCP port cscRdrDestPort.")


# Notifications groups

cscRdrNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 2, 2, 2)
)
cscRdrNotificationGroup.setObjects(
      *(("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrActiveConnectionTrap"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrCategoryStoppedDiscardingReportsTrap"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrCategoryDiscardingReportsTrap"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrNoActiveConnectionTrap"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrConnectionStatusDownTrap"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrConnectionStatusUpTrap"))
)
if mibBuilder.loadTexts:
    cscRdrNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cscRdrNotificationGroup.setDescription("This group contains notifications for this MIB.")


# Agent capabilities


# Module compliance

cscRdrCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 637, 2, 1, 1)
)
cscRdrCompliance.setObjects(
      *(("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrObjectGroup"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrNotificationGroup"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrCounterDiscontinuityGroup"),
        ("CISCO-SERVICE-CONTROL-RDR-MIB", "cscRdrNotifsControlGroup"))
)
if mibBuilder.loadTexts:
    cscRdrCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cscRdrCompliance.setDescription("The compliance statement for SNMP Agents which implement this MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SERVICE-CONTROL-RDR-MIB",
    **{"ciscoServiceControlRdrMIB": ciscoServiceControlRdrMIB,
       "ciscoSCRdrMIBNotifs": ciscoSCRdrMIBNotifs,
       "cscRdrCategoryStoppedDiscardingReportsTrap": cscRdrCategoryStoppedDiscardingReportsTrap,
       "cscRdrCategoryDiscardingReportsTrap": cscRdrCategoryDiscardingReportsTrap,
       "cscRdrNoActiveConnectionTrap": cscRdrNoActiveConnectionTrap,
       "cscRdrConnectionStatusDownTrap": cscRdrConnectionStatusDownTrap,
       "cscRdrActiveConnectionTrap": cscRdrActiveConnectionTrap,
       "cscRdrConnectionStatusUpTrap": cscRdrConnectionStatusUpTrap,
       "ciscoSCRdrMIBObjects": ciscoSCRdrMIBObjects,
       "cscRdrFormatterTable": cscRdrFormatterTable,
       "cscRdrFormatterEntry": cscRdrFormatterEntry,
       "cscRdrFormatterEnable": cscRdrFormatterEnable,
       "cscRdrFormatterNumSentReports": cscRdrFormatterNumSentReports,
       "cscRdrFormatterNumDiscardedReports": cscRdrFormatterNumDiscardedReports,
       "cscRdrFormatterReportRate": cscRdrFormatterReportRate,
       "cscRdrFormatterReportRatePeak": cscRdrFormatterReportRatePeak,
       "cscRdrFormatterReportRatePeakTime": cscRdrFormatterReportRatePeakTime,
       "cscRdrFormatterProtocol": cscRdrFormatterProtocol,
       "cscRdrFormatterForwardingMode": cscRdrFormatterForwardingMode,
       "cscRdrDestTable": cscRdrDestTable,
       "cscRdrDestEntry": cscRdrDestEntry,
       "cscRdrDestIndex": cscRdrDestIndex,
       "cscRdrDestInetAddressType": cscRdrDestInetAddressType,
       "cscRdrDestInetAddress": cscRdrDestInetAddress,
       "cscRdrDestPort": cscRdrDestPort,
       "cscRdrDestPriority": cscRdrDestPriority,
       "cscRdrDestStatus": cscRdrDestStatus,
       "cscRdrDestConnectionStatus": cscRdrDestConnectionStatus,
       "cscRdrDestNumSentReports": cscRdrDestNumSentReports,
       "cscRdrDestNumDiscardedReports": cscRdrDestNumDiscardedReports,
       "cscRdrDestReportRate": cscRdrDestReportRate,
       "cscRdrCategoryTable": cscRdrCategoryTable,
       "cscRdrCategoryEntry": cscRdrCategoryEntry,
       "cscRdrCategoryIndex": cscRdrCategoryIndex,
       "cscRdrCategoryID": cscRdrCategoryID,
       "cscRdrCategoryName": cscRdrCategoryName,
       "cscRdrCategoryNumSentReports": cscRdrCategoryNumSentReports,
       "cscRdrCategoryNumDiscardedReports": cscRdrCategoryNumDiscardedReports,
       "cscRdrCategoryReportRate": cscRdrCategoryReportRate,
       "cscRdrCategoryNumQueuedReports": cscRdrCategoryNumQueuedReports,
       "cscRdrCategoryDestTable": cscRdrCategoryDestTable,
       "cscRdrCategoryDestEntry": cscRdrCategoryDestEntry,
       "cscRdrCategoryDestPriority": cscRdrCategoryDestPriority,
       "cscRdrCategoryDestStatus": cscRdrCategoryDestStatus,
       "cscRdrNotifsConfig": cscRdrNotifsConfig,
       "cscRdrReportsEnableNotifs": cscRdrReportsEnableNotifs,
       "cscRdrCounterDiscontinuityTime": cscRdrCounterDiscontinuityTime,
       "ciscoSCRdrMIBConform": ciscoSCRdrMIBConform,
       "cscRdrMIBCompliances": cscRdrMIBCompliances,
       "cscRdrCompliance": cscRdrCompliance,
       "cscRdrMIBGroups": cscRdrMIBGroups,
       "cscRdrObjectGroup": cscRdrObjectGroup,
       "cscRdrNotificationGroup": cscRdrNotificationGroup,
       "cscRdrNotifsControlGroup": cscRdrNotifsControlGroup,
       "cscRdrCounterDiscontinuityGroup": cscRdrCounterDiscontinuityGroup}
)
