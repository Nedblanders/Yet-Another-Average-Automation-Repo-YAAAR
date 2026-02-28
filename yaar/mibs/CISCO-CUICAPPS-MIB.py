# SNMP MIB module (CISCO-CUICAPPS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CUICAPPS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:11:19 2026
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

(CiscoURLString,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoURLString")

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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoCuicappsMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 718)
)
if mibBuilder.loadTexts:
    ciscoCuicappsMIB.setRevisions(
        ("2010-01-23 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoCuicappsMIB.setLastUpdated("201001230000Z")
if mibBuilder.loadTexts:
    ciscoCuicappsMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCuicappsMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cse-dev-intelsuite@cisco.com")
if mibBuilder.loadTexts:
    ciscoCuicappsMIB.setDescription("The Cisco Unified Intelligence Center (CUIC) is a scalable robust and secure reporting solution for contact center applications. The CUIC application can be deployed on multiple servers that form a cluster, where each server hosts a reporting engine. The CISCO-CUICAPPS-MIB defines objects that describe instrumentation implemented by the components comprising CUIC. DEFINITION OF TERMS AND ACRONYMS CUIC Cisco Unified Intelligence Center cluster A group of CUIC servers deployed and associated to form high availability model. sub system A subsystem is a coherent and somewhat independent component of a larger system. Service A functional component of the CUIC application publisher A server in a CUIC cluster which provides administration facility. first node Publisher node is alternatively referred as first node. Connector A CUIC Tomcat Connector represents an endpoint that receives requests and sends responses. The Connector handles HTTP/HTTPS requests and sends HTTP/HTTPS responses that occur when CUIC - related web pages are accessed. data source Data source is a connection to a database server.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CuicServiceStatus(TextualConvention, Integer32):
    status = "current"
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
        *(("inService", 1),
          ("partialService", 2),
          ("notResponding", 3),
          ("unknown", 4))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention denotes the run status of a CUIC's service. The value is the result of evaluating the current run status of each of the individual elements associated with the service. 'inService' The service is up and running optimally. 'partialService' Some of the components comprising the application are not running; service is in warning state. 'notResponding' The service is either shut down or not responding. 'unknown' The service status is unknown"


class CuicSubsystemId(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "Sub System ID is five digit unique identifier for a given CUIC server in a cluster. For example an the value could be like 43009."


# MIB Managed Objects in the order of their OIDs

_CiscoCuicappsMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoCuicappsMIBNotifs = _CiscoCuicappsMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 0)
)
_CiscoCuicappsMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCuicappsMIBObjects = _CiscoCuicappsMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1)
)
_CuicGeneralInfoTable_Object = MibTable
cuicGeneralInfoTable = _CuicGeneralInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 1)
)
if mibBuilder.loadTexts:
    cuicGeneralInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    cuicGeneralInfoTable.setDescription("This table contains a list of CUIC servers")
_CuicGeneralInfoEntry_Object = MibTableRow
cuicGeneralInfoEntry = _CuicGeneralInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 1, 1)
)
cuicGeneralInfoEntry.setIndexNames(
    (0, "CISCO-CUICAPPS-MIB", "cuicGeneralInfoIndex"),
)
if mibBuilder.loadTexts:
    cuicGeneralInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    cuicGeneralInfoEntry.setDescription("An entry in this table represents a CUIC server in this cluster. A row will be created in this table, whenever a new server is being added to this cluster. And a row will be deleted when a server is being removed from this cluster.")
_CuicGeneralInfoIndex_Type = CuicSubsystemId
_CuicGeneralInfoIndex_Object = MibTableColumn
cuicGeneralInfoIndex = _CuicGeneralInfoIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 1, 1, 1),
    _CuicGeneralInfoIndex_Type()
)
cuicGeneralInfoIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cuicGeneralInfoIndex.setStatus("current")
if mibBuilder.loadTexts:
    cuicGeneralInfoIndex.setDescription("This object indicates the sub-system identifier assigned to the CUIC reporting component.")
_CuicGeneralInfoServerName_Type = SnmpAdminString
_CuicGeneralInfoServerName_Object = MibTableColumn
cuicGeneralInfoServerName = _CuicGeneralInfoServerName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 1, 1, 2),
    _CuicGeneralInfoServerName_Type()
)
cuicGeneralInfoServerName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicGeneralInfoServerName.setStatus("current")
if mibBuilder.loadTexts:
    cuicGeneralInfoServerName.setDescription("This object indicates the host name of a CUIC server.")
_CuicGeneralInfoServerDescription_Type = SnmpAdminString
_CuicGeneralInfoServerDescription_Object = MibTableColumn
cuicGeneralInfoServerDescription = _CuicGeneralInfoServerDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 1, 1, 3),
    _CuicGeneralInfoServerDescription_Type()
)
cuicGeneralInfoServerDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicGeneralInfoServerDescription.setStatus("current")
if mibBuilder.loadTexts:
    cuicGeneralInfoServerDescription.setDescription("This object indicates a textual description of the CUIC application installed on this server. This information is same as description entered for the application during installation.")
_CuicGeneralInfoVersion_Type = SnmpAdminString
_CuicGeneralInfoVersion_Object = MibTableColumn
cuicGeneralInfoVersion = _CuicGeneralInfoVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 1, 1, 4),
    _CuicGeneralInfoVersion_Type()
)
cuicGeneralInfoVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicGeneralInfoVersion.setStatus("current")
if mibBuilder.loadTexts:
    cuicGeneralInfoVersion.setDescription("This object indicates the version number of the CUIC software installed on the server. The following illustrates the format of the value for an instance of this object: CUIC_<major>_<minor>_<buildnumber> where, <major> is an integer denoting Major revision number. <minor> is an integer denoting minor revision number. <buildnumebr> is an integer denoting the build number.")
_CuicGeneralInfoStartTime_Type = DateAndTime
_CuicGeneralInfoStartTime_Object = MibTableColumn
cuicGeneralInfoStartTime = _CuicGeneralInfoStartTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 1, 1, 5),
    _CuicGeneralInfoStartTime_Type()
)
cuicGeneralInfoStartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicGeneralInfoStartTime.setStatus("current")
if mibBuilder.loadTexts:
    cuicGeneralInfoStartTime.setDescription("This object indicates the CUIC application server starting time.")
_CuicGeneralInfoTimeZoneName_Type = SnmpAdminString
_CuicGeneralInfoTimeZoneName_Object = MibTableColumn
cuicGeneralInfoTimeZoneName = _CuicGeneralInfoTimeZoneName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 1, 1, 6),
    _CuicGeneralInfoTimeZoneName_Type()
)
cuicGeneralInfoTimeZoneName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicGeneralInfoTimeZoneName.setStatus("current")
if mibBuilder.loadTexts:
    cuicGeneralInfoTimeZoneName.setDescription("This object indicates the time zone where the CUIC server is physically located.")
_CuicGeneralInfoSystemStatus_Type = CuicServiceStatus
_CuicGeneralInfoSystemStatus_Object = MibTableColumn
cuicGeneralInfoSystemStatus = _CuicGeneralInfoSystemStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 1, 1, 7),
    _CuicGeneralInfoSystemStatus_Type()
)
cuicGeneralInfoSystemStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicGeneralInfoSystemStatus.setStatus("current")
if mibBuilder.loadTexts:
    cuicGeneralInfoSystemStatus.setDescription("This object indicates, last known status of the application.")
_CuicGeneralInfoOpsConsoleURL_Type = CiscoURLString
_CuicGeneralInfoOpsConsoleURL_Object = MibTableColumn
cuicGeneralInfoOpsConsoleURL = _CuicGeneralInfoOpsConsoleURL_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 1, 1, 8),
    _CuicGeneralInfoOpsConsoleURL_Type()
)
cuicGeneralInfoOpsConsoleURL.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicGeneralInfoOpsConsoleURL.setStatus("current")
if mibBuilder.loadTexts:
    cuicGeneralInfoOpsConsoleURL.setDescription("This object indicates the URL for CUIC operations Console web server. The operations console offers a web-based, centralized interface for mapping and summarizing the solution network configuration, setting and displaying configuration information on a batch or per-Device basis and storing local copies of those configurations. Other functions include troubleshooting, health monitoring and direct administration.")


class _CuicGeneralInfoEnableNotifications_Type(TruthValue):
    """Custom type cuicGeneralInfoEnableNotifications based on TruthValue"""
    defaultValue = 1


_CuicGeneralInfoEnableNotifications_Type.__name__ = "TruthValue"
_CuicGeneralInfoEnableNotifications_Object = MibTableColumn
cuicGeneralInfoEnableNotifications = _CuicGeneralInfoEnableNotifications_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 1, 1, 9),
    _CuicGeneralInfoEnableNotifications_Type()
)
cuicGeneralInfoEnableNotifications.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cuicGeneralInfoEnableNotifications.setStatus("current")
if mibBuilder.loadTexts:
    cuicGeneralInfoEnableNotifications.setDescription("This object specifies the notification status to management station, to disable and alternatively enable outbound notifications on this server.")
_CuicLicenseInfoTable_Object = MibTable
cuicLicenseInfoTable = _CuicLicenseInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 2)
)
if mibBuilder.loadTexts:
    cuicLicenseInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    cuicLicenseInfoTable.setDescription("This table contains a list of CUIC servers where license is instaled on. Usually license is installed on a publisher node.")
_CuicLicenseInfoEntry_Object = MibTableRow
cuicLicenseInfoEntry = _CuicLicenseInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 2, 1)
)
cuicLicenseInfoEntry.setIndexNames(
    (0, "CISCO-CUICAPPS-MIB", "cuicLicenseInfoIndex"),
)
if mibBuilder.loadTexts:
    cuicLicenseInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    cuicLicenseInfoEntry.setDescription("An entry in this table describes a CUIC server's licensing details. A row will be created in this table, whenever a CUIC license is installed on a server in this cluster.")
_CuicLicenseInfoIndex_Type = CuicSubsystemId
_CuicLicenseInfoIndex_Object = MibTableColumn
cuicLicenseInfoIndex = _CuicLicenseInfoIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 2, 1, 1),
    _CuicLicenseInfoIndex_Type()
)
cuicLicenseInfoIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cuicLicenseInfoIndex.setStatus("current")
if mibBuilder.loadTexts:
    cuicLicenseInfoIndex.setDescription("This object indicates the sub-system identifier assigned to the CUIC reporting component.")


class _CuicLicenseInfoType_Type(Integer32):
    """Custom type cuicLicenseInfoType based on Integer32"""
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
        *(("unknown", 1),
          ("trial", 2),
          ("standard", 3),
          ("premium", 4))
    )


_CuicLicenseInfoType_Type.__name__ = "Integer32"
_CuicLicenseInfoType_Object = MibTableColumn
cuicLicenseInfoType = _CuicLicenseInfoType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 2, 1, 2),
    _CuicLicenseInfoType_Type()
)
cuicLicenseInfoType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicLicenseInfoType.setStatus("current")
if mibBuilder.loadTexts:
    cuicLicenseInfoType.setDescription("This object specifies the type of license installed. trial license exipire in 90 days. standard and premium license supports unlimited number of users but latter supports premium features.")
_CuicLicenseInfoStartTime_Type = DateAndTime
_CuicLicenseInfoStartTime_Object = MibTableColumn
cuicLicenseInfoStartTime = _CuicLicenseInfoStartTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 2, 1, 3),
    _CuicLicenseInfoStartTime_Type()
)
cuicLicenseInfoStartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicLicenseInfoStartTime.setStatus("current")
if mibBuilder.loadTexts:
    cuicLicenseInfoStartTime.setDescription("This object specifies the CUIC application license install time.")
_CuicLicenseInfoExpirationTime_Type = DateAndTime
_CuicLicenseInfoExpirationTime_Object = MibTableColumn
cuicLicenseInfoExpirationTime = _CuicLicenseInfoExpirationTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 2, 1, 4),
    _CuicLicenseInfoExpirationTime_Type()
)
cuicLicenseInfoExpirationTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicLicenseInfoExpirationTime.setStatus("current")
if mibBuilder.loadTexts:
    cuicLicenseInfoExpirationTime.setDescription("This object specifies the CUIC application license expiration time.")
_CuicLicenseInfoHost_Type = SnmpAdminString
_CuicLicenseInfoHost_Object = MibTableColumn
cuicLicenseInfoHost = _CuicLicenseInfoHost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 2, 1, 5),
    _CuicLicenseInfoHost_Type()
)
cuicLicenseInfoHost.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicLicenseInfoHost.setStatus("current")
if mibBuilder.loadTexts:
    cuicLicenseInfoHost.setDescription("This object specifies the host name of the publisher node. CUIC license will be installed on publisher node of the CUIC cluster.")
_CuicReportingTable_Object = MibTable
cuicReportingTable = _CuicReportingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 3)
)
if mibBuilder.loadTexts:
    cuicReportingTable.setStatus("current")
if mibBuilder.loadTexts:
    cuicReportingTable.setDescription("This table contains a list of CUIC Reporting Engine. CUIC is a reporting software for Cisco Call Center application and reporting engine is a main component of this application.")
_CuicReportingEntry_Object = MibTableRow
cuicReportingEntry = _CuicReportingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 3, 1)
)
cuicReportingEntry.setIndexNames(
    (0, "CISCO-CUICAPPS-MIB", "cuicReportingIndex"),
)
if mibBuilder.loadTexts:
    cuicReportingEntry.setStatus("current")
if mibBuilder.loadTexts:
    cuicReportingEntry.setDescription("An entry in this table describes a CUIC server's report engine statistics. A row will be created in this table, whenever a new server is being added to this cluster. And a row will be deleted when a server is being removed from this cluster.")
_CuicReportingIndex_Type = CuicSubsystemId
_CuicReportingIndex_Object = MibTableColumn
cuicReportingIndex = _CuicReportingIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 3, 1, 1),
    _CuicReportingIndex_Type()
)
cuicReportingIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cuicReportingIndex.setStatus("current")
if mibBuilder.loadTexts:
    cuicReportingIndex.setDescription("This object indicates the sub-system identifier assigned to the CUIC reporting component.")
_CuicReportingDataSourceCount_Type = Gauge32
_CuicReportingDataSourceCount_Object = MibTableColumn
cuicReportingDataSourceCount = _CuicReportingDataSourceCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 3, 1, 2),
    _CuicReportingDataSourceCount_Type()
)
cuicReportingDataSourceCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicReportingDataSourceCount.setStatus("current")
if mibBuilder.loadTexts:
    cuicReportingDataSourceCount.setUnits("data sources")
if mibBuilder.loadTexts:
    cuicReportingDataSourceCount.setDescription("This object indicates the number of data sources configured on the CUIC application. CUIC application require data source connection to be setup to a database server. CUIC reports read data from an associated and data source.")
_CuicReportingEngineStatus_Type = CuicServiceStatus
_CuicReportingEngineStatus_Object = MibTableColumn
cuicReportingEngineStatus = _CuicReportingEngineStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 3, 1, 3),
    _CuicReportingEngineStatus_Type()
)
cuicReportingEngineStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicReportingEngineStatus.setStatus("current")
if mibBuilder.loadTexts:
    cuicReportingEngineStatus.setDescription("This object indicates the last known status of the Reporting Engine component. The CUIC Reporting Engine component is responsible for fetching data from data source and pass it to a report.")
_CuicReportingHistoricalReportDefinitionCount_Type = Gauge32
_CuicReportingHistoricalReportDefinitionCount_Object = MibTableColumn
cuicReportingHistoricalReportDefinitionCount = _CuicReportingHistoricalReportDefinitionCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 3, 1, 4),
    _CuicReportingHistoricalReportDefinitionCount_Type()
)
cuicReportingHistoricalReportDefinitionCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicReportingHistoricalReportDefinitionCount.setStatus("current")
if mibBuilder.loadTexts:
    cuicReportingHistoricalReportDefinitionCount.setUnits("report definitions")
if mibBuilder.loadTexts:
    cuicReportingHistoricalReportDefinitionCount.setDescription("This object indicates the number of historical report definitions installed on the CUIC application. A Report definition is template for a report. A report has an association with a report definition. CUIC application has two types of report definitions: real time and historical.")
_CuicReportingRealTimeReportDefinitionCount_Type = Gauge32
_CuicReportingRealTimeReportDefinitionCount_Object = MibTableColumn
cuicReportingRealTimeReportDefinitionCount = _CuicReportingRealTimeReportDefinitionCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 3, 1, 5),
    _CuicReportingRealTimeReportDefinitionCount_Type()
)
cuicReportingRealTimeReportDefinitionCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicReportingRealTimeReportDefinitionCount.setStatus("current")
if mibBuilder.loadTexts:
    cuicReportingRealTimeReportDefinitionCount.setUnits("report definitions")
if mibBuilder.loadTexts:
    cuicReportingRealTimeReportDefinitionCount.setDescription("This object indicates the number of real time reports installed on the CUIC application. A Report definition is template for a report. A report has an association with a report definition. CUIC application has two types of reports: real time and historical.")
_CuicReportingHistoricalReportRunning_Type = Gauge32
_CuicReportingHistoricalReportRunning_Object = MibTableColumn
cuicReportingHistoricalReportRunning = _CuicReportingHistoricalReportRunning_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 3, 1, 6),
    _CuicReportingHistoricalReportRunning_Type()
)
cuicReportingHistoricalReportRunning.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicReportingHistoricalReportRunning.setStatus("current")
if mibBuilder.loadTexts:
    cuicReportingHistoricalReportRunning.setUnits("reports")
if mibBuilder.loadTexts:
    cuicReportingHistoricalReportRunning.setDescription("This object indicates the number of historical reports that are currently running.")
_CuicReportingHistoricalReportWaiting_Type = Gauge32
_CuicReportingHistoricalReportWaiting_Object = MibTableColumn
cuicReportingHistoricalReportWaiting = _CuicReportingHistoricalReportWaiting_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 3, 1, 7),
    _CuicReportingHistoricalReportWaiting_Type()
)
cuicReportingHistoricalReportWaiting.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicReportingHistoricalReportWaiting.setStatus("current")
if mibBuilder.loadTexts:
    cuicReportingHistoricalReportWaiting.setUnits("reports")
if mibBuilder.loadTexts:
    cuicReportingHistoricalReportWaiting.setDescription("This object indicates the number of historical reports that are currently waiting to execute.")
_CuicReportingTotalKickedOffHistoricalReports_Type = Counter32
_CuicReportingTotalKickedOffHistoricalReports_Object = MibTableColumn
cuicReportingTotalKickedOffHistoricalReports = _CuicReportingTotalKickedOffHistoricalReports_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 3, 1, 8),
    _CuicReportingTotalKickedOffHistoricalReports_Type()
)
cuicReportingTotalKickedOffHistoricalReports.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicReportingTotalKickedOffHistoricalReports.setStatus("current")
if mibBuilder.loadTexts:
    cuicReportingTotalKickedOffHistoricalReports.setUnits("reports")
if mibBuilder.loadTexts:
    cuicReportingTotalKickedOffHistoricalReports.setDescription("This object indicates the total number of historical reports that have been launched.")
_CuicReportingRealTimeReportRunning_Type = Gauge32
_CuicReportingRealTimeReportRunning_Object = MibTableColumn
cuicReportingRealTimeReportRunning = _CuicReportingRealTimeReportRunning_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 3, 1, 9),
    _CuicReportingRealTimeReportRunning_Type()
)
cuicReportingRealTimeReportRunning.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicReportingRealTimeReportRunning.setStatus("current")
if mibBuilder.loadTexts:
    cuicReportingRealTimeReportRunning.setUnits("reports")
if mibBuilder.loadTexts:
    cuicReportingRealTimeReportRunning.setDescription("This object indicates the number of real time reports that are currently running.")
_CuicReportingTotalKickedOffRealTimeReports_Type = Counter32
_CuicReportingTotalKickedOffRealTimeReports_Object = MibTableColumn
cuicReportingTotalKickedOffRealTimeReports = _CuicReportingTotalKickedOffRealTimeReports_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 3, 1, 10),
    _CuicReportingTotalKickedOffRealTimeReports_Type()
)
cuicReportingTotalKickedOffRealTimeReports.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicReportingTotalKickedOffRealTimeReports.setStatus("current")
if mibBuilder.loadTexts:
    cuicReportingTotalKickedOffRealTimeReports.setUnits("reports")
if mibBuilder.loadTexts:
    cuicReportingTotalKickedOffRealTimeReports.setDescription("This object indicates the total number of real time reports that have been launched.")
_CuicReportingRealTimeReportWaiting_Type = Gauge32
_CuicReportingRealTimeReportWaiting_Object = MibTableColumn
cuicReportingRealTimeReportWaiting = _CuicReportingRealTimeReportWaiting_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 3, 1, 11),
    _CuicReportingRealTimeReportWaiting_Type()
)
cuicReportingRealTimeReportWaiting.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicReportingRealTimeReportWaiting.setStatus("current")
if mibBuilder.loadTexts:
    cuicReportingRealTimeReportWaiting.setUnits("reports")
if mibBuilder.loadTexts:
    cuicReportingRealTimeReportWaiting.setDescription("This object indicates the number of real time reports that are currently waiting to be executed.")
_CuicSchedulerTable_Object = MibTable
cuicSchedulerTable = _CuicSchedulerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 4)
)
if mibBuilder.loadTexts:
    cuicSchedulerTable.setStatus("current")
if mibBuilder.loadTexts:
    cuicSchedulerTable.setDescription("This table contains a list of CUIC Scheduler Component. The Scheduler is a component that allows users to run reports at some time in the future. Either once or periodically and have the reports be delivered via email or show in a dashboard.")
_CuicSchedulerEntry_Object = MibTableRow
cuicSchedulerEntry = _CuicSchedulerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 4, 1)
)
cuicSchedulerEntry.setIndexNames(
    (0, "CISCO-CUICAPPS-MIB", "cuicSchedulerIndex"),
)
if mibBuilder.loadTexts:
    cuicSchedulerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cuicSchedulerEntry.setDescription("An entry in this table describes a CUIC server's scheduler component health and statistics. A row will be created in this table, whenever Scheduler Component is enabled on a server in this cluster. Usually Scheduler is enabled on publisher node.")
_CuicSchedulerIndex_Type = CuicSubsystemId
_CuicSchedulerIndex_Object = MibTableColumn
cuicSchedulerIndex = _CuicSchedulerIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 4, 1, 1),
    _CuicSchedulerIndex_Type()
)
cuicSchedulerIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cuicSchedulerIndex.setStatus("current")
if mibBuilder.loadTexts:
    cuicSchedulerIndex.setDescription("This object indicates the sub-system identifier assigned to the CUIC reporting component.")
_CuicSchedulerStatus_Type = CuicServiceStatus
_CuicSchedulerStatus_Object = MibTableColumn
cuicSchedulerStatus = _CuicSchedulerStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 4, 1, 2),
    _CuicSchedulerStatus_Type()
)
cuicSchedulerStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicSchedulerStatus.setStatus("current")
if mibBuilder.loadTexts:
    cuicSchedulerStatus.setDescription("This object indicates the status of the Report Scheduler engine.")
_CuicSchedulerEmailServerStatus_Type = CuicServiceStatus
_CuicSchedulerEmailServerStatus_Object = MibTableColumn
cuicSchedulerEmailServerStatus = _CuicSchedulerEmailServerStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 4, 1, 3),
    _CuicSchedulerEmailServerStatus_Type()
)
cuicSchedulerEmailServerStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicSchedulerEmailServerStatus.setStatus("current")
if mibBuilder.loadTexts:
    cuicSchedulerEmailServerStatus.setDescription("This object indicates the status of the emailing server. The Report Scheduler allows users to run reports at some time in future. Either once or periodically and have the report results be delivered via email.")
_CuicSchedulerJobsCompletedCount_Type = Counter32
_CuicSchedulerJobsCompletedCount_Object = MibTableColumn
cuicSchedulerJobsCompletedCount = _CuicSchedulerJobsCompletedCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 4, 1, 4),
    _CuicSchedulerJobsCompletedCount_Type()
)
cuicSchedulerJobsCompletedCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicSchedulerJobsCompletedCount.setStatus("current")
if mibBuilder.loadTexts:
    cuicSchedulerJobsCompletedCount.setUnits("jobs")
if mibBuilder.loadTexts:
    cuicSchedulerJobsCompletedCount.setDescription("This object indicates the number of jobs that the scheduler service has completed.")
_CuicSchedulerJobsRunningCount_Type = Gauge32
_CuicSchedulerJobsRunningCount_Object = MibTableColumn
cuicSchedulerJobsRunningCount = _CuicSchedulerJobsRunningCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 4, 1, 5),
    _CuicSchedulerJobsRunningCount_Type()
)
cuicSchedulerJobsRunningCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicSchedulerJobsRunningCount.setStatus("current")
if mibBuilder.loadTexts:
    cuicSchedulerJobsRunningCount.setUnits("jobs")
if mibBuilder.loadTexts:
    cuicSchedulerJobsRunningCount.setDescription("This object indicates the number of jobs that the scheduler service is currently running.")
_CuicSchedulerJobsFailedCount_Type = Counter32
_CuicSchedulerJobsFailedCount_Object = MibTableColumn
cuicSchedulerJobsFailedCount = _CuicSchedulerJobsFailedCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 4, 1, 6),
    _CuicSchedulerJobsFailedCount_Type()
)
cuicSchedulerJobsFailedCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicSchedulerJobsFailedCount.setStatus("current")
if mibBuilder.loadTexts:
    cuicSchedulerJobsFailedCount.setUnits("jobs")
if mibBuilder.loadTexts:
    cuicSchedulerJobsFailedCount.setDescription("This object indicates the number of jobs that the scheduler service has failed to complete successfully.")
_CuicDbInfoTable_Object = MibTable
cuicDbInfoTable = _CuicDbInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 5)
)
if mibBuilder.loadTexts:
    cuicDbInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    cuicDbInfoTable.setDescription("This table contains a list database servers. CUIC reporting server uses database to store reports and configurations.")
_CuicDbInfoEntry_Object = MibTableRow
cuicDbInfoEntry = _CuicDbInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 5, 1)
)
cuicDbInfoEntry.setIndexNames(
    (0, "CISCO-CUICAPPS-MIB", "cuicDbInfoIndex"),
)
if mibBuilder.loadTexts:
    cuicDbInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    cuicDbInfoEntry.setDescription("An entry in this table describes a CUIC server's database service disk space usage and status. A row will be created in this table, whenever a new server is being added to this cluster. And a row will be deleted when a server is being removed from this cluster.")
_CuicDbInfoIndex_Type = CuicSubsystemId
_CuicDbInfoIndex_Object = MibTableColumn
cuicDbInfoIndex = _CuicDbInfoIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 5, 1, 1),
    _CuicDbInfoIndex_Type()
)
cuicDbInfoIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cuicDbInfoIndex.setStatus("current")
if mibBuilder.loadTexts:
    cuicDbInfoIndex.setDescription("This object indicates the sub-system identifier assigned to the CUIC reporting component.")
_CuicDbInfoStatus_Type = CuicServiceStatus
_CuicDbInfoStatus_Object = MibTableColumn
cuicDbInfoStatus = _CuicDbInfoStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 5, 1, 2),
    _CuicDbInfoStatus_Type()
)
cuicDbInfoStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicDbInfoStatus.setStatus("current")
if mibBuilder.loadTexts:
    cuicDbInfoStatus.setDescription("This object indicates the status of the Database Server.")
_CuicDbInfoReplicationStatus_Type = CuicServiceStatus
_CuicDbInfoReplicationStatus_Object = MibTableColumn
cuicDbInfoReplicationStatus = _CuicDbInfoReplicationStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 5, 1, 3),
    _CuicDbInfoReplicationStatus_Type()
)
cuicDbInfoReplicationStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicDbInfoReplicationStatus.setStatus("current")
if mibBuilder.loadTexts:
    cuicDbInfoReplicationStatus.setDescription("This object indicates the status of replication server. CUIC replicates a database to other CUIC servers in a cluster.")


class _CuicDbInfoTmpSpaceUsed_Type(Gauge32):
    """Custom type cuicDbInfoTmpSpaceUsed based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CuicDbInfoTmpSpaceUsed_Type.__name__ = "Gauge32"
_CuicDbInfoTmpSpaceUsed_Object = MibTableColumn
cuicDbInfoTmpSpaceUsed = _CuicDbInfoTmpSpaceUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 5, 1, 4),
    _CuicDbInfoTmpSpaceUsed_Type()
)
cuicDbInfoTmpSpaceUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicDbInfoTmpSpaceUsed.setStatus("current")
if mibBuilder.loadTexts:
    cuicDbInfoTmpSpaceUsed.setUnits("percent")
if mibBuilder.loadTexts:
    cuicDbInfoTmpSpaceUsed.setDescription("This object indicates the percentage temporary disk space used.")


class _CuicDbInfoSpaceUsed_Type(Gauge32):
    """Custom type cuicDbInfoSpaceUsed based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CuicDbInfoSpaceUsed_Type.__name__ = "Gauge32"
_CuicDbInfoSpaceUsed_Object = MibTableColumn
cuicDbInfoSpaceUsed = _CuicDbInfoSpaceUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 5, 1, 5),
    _CuicDbInfoSpaceUsed_Type()
)
cuicDbInfoSpaceUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicDbInfoSpaceUsed.setStatus("current")
if mibBuilder.loadTexts:
    cuicDbInfoSpaceUsed.setUnits("percent")
if mibBuilder.loadTexts:
    cuicDbInfoSpaceUsed.setDescription("This object indicates the percentage database disk space.")
_CuicClusterTable_Object = MibTable
cuicClusterTable = _CuicClusterTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 6)
)
if mibBuilder.loadTexts:
    cuicClusterTable.setStatus("current")
if mibBuilder.loadTexts:
    cuicClusterTable.setDescription("This table contains a list of cluster information. CUIC can consist of multiple servers that form a cluster.")
_CuicClusterEntry_Object = MibTableRow
cuicClusterEntry = _CuicClusterEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 6, 1)
)
cuicClusterEntry.setIndexNames(
    (0, "CISCO-CUICAPPS-MIB", "cuicClusterIndex"),
)
if mibBuilder.loadTexts:
    cuicClusterEntry.setStatus("current")
if mibBuilder.loadTexts:
    cuicClusterEntry.setDescription("An entry in this table describes a CUIC cluster.")
_CuicClusterIndex_Type = CuicSubsystemId
_CuicClusterIndex_Object = MibTableColumn
cuicClusterIndex = _CuicClusterIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 6, 1, 1),
    _CuicClusterIndex_Type()
)
cuicClusterIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cuicClusterIndex.setStatus("current")
if mibBuilder.loadTexts:
    cuicClusterIndex.setDescription("This object indicates the sub-system identifier assigned to the CUIC reporting component.")
_CuicClusterName_Type = SnmpAdminString
_CuicClusterName_Object = MibTableColumn
cuicClusterName = _CuicClusterName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 6, 1, 2),
    _CuicClusterName_Type()
)
cuicClusterName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicClusterName.setStatus("current")
if mibBuilder.loadTexts:
    cuicClusterName.setDescription("This object specifies the unique name of cluster. At any point in time, the cluster name helps in associating a device to any given cluster.")
_CuicClusterServerCount_Type = Gauge32
_CuicClusterServerCount_Object = MibTableColumn
cuicClusterServerCount = _CuicClusterServerCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 6, 1, 3),
    _CuicClusterServerCount_Type()
)
cuicClusterServerCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicClusterServerCount.setStatus("current")
if mibBuilder.loadTexts:
    cuicClusterServerCount.setUnits("servers")
if mibBuilder.loadTexts:
    cuicClusterServerCount.setDescription("This object specifies the number of CUIC servers in this cluster.")
_CuicClusterFirstNodeName_Type = SnmpAdminString
_CuicClusterFirstNodeName_Object = MibTableColumn
cuicClusterFirstNodeName = _CuicClusterFirstNodeName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 6, 1, 4),
    _CuicClusterFirstNodeName_Type()
)
cuicClusterFirstNodeName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicClusterFirstNodeName.setStatus("current")
if mibBuilder.loadTexts:
    cuicClusterFirstNodeName.setDescription("This object specifies the hostname of the first node server (Publisher node).")
_CuicDatasourceTable_Object = MibTable
cuicDatasourceTable = _CuicDatasourceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 7)
)
if mibBuilder.loadTexts:
    cuicDatasourceTable.setStatus("current")
if mibBuilder.loadTexts:
    cuicDatasourceTable.setDescription("This table contains a list of data sources configured in CUIC server. The data for the report has to come from a database server. There will be data sources configured in the CUIC application to connect to a particular database.")
_CuicDatasourceEntry_Object = MibTableRow
cuicDatasourceEntry = _CuicDatasourceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 7, 1)
)
cuicDatasourceEntry.setIndexNames(
    (0, "CISCO-CUICAPPS-MIB", "cuicDatasourceIndex"),
)
if mibBuilder.loadTexts:
    cuicDatasourceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cuicDatasourceEntry.setDescription("An entry in this table describes a CUIC data source configured on this CUIC server. A row will be created in this table, whenever a new data source is being configured on this server. And a row will be deleted when a configured data source is being removed from this server.")


class _CuicDatasourceIndex_Type(Unsigned32):
    """Custom type cuicDatasourceIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_CuicDatasourceIndex_Type.__name__ = "Unsigned32"
_CuicDatasourceIndex_Object = MibTableColumn
cuicDatasourceIndex = _CuicDatasourceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 7, 1, 1),
    _CuicDatasourceIndex_Type()
)
cuicDatasourceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cuicDatasourceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cuicDatasourceIndex.setDescription("This object indicates a row index which is an integer starting from value one.")
_CuicDatasourceName_Type = SnmpAdminString
_CuicDatasourceName_Object = MibTableColumn
cuicDatasourceName = _CuicDatasourceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 7, 1, 2),
    _CuicDatasourceName_Type()
)
cuicDatasourceName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicDatasourceName.setStatus("current")
if mibBuilder.loadTexts:
    cuicDatasourceName.setDescription("This object indicates the name of the data source configured in the CUIC application.")


class _CuicDatasourceStatus_Type(Integer32):
    """Custom type cuicDatasourceStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("online", 1),
          ("offline", 2),
          ("unknown", 3))
    )


_CuicDatasourceStatus_Type.__name__ = "Integer32"
_CuicDatasourceStatus_Object = MibTableColumn
cuicDatasourceStatus = _CuicDatasourceStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 7, 1, 3),
    _CuicDatasourceStatus_Type()
)
cuicDatasourceStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicDatasourceStatus.setStatus("current")
if mibBuilder.loadTexts:
    cuicDatasourceStatus.setDescription("This object indicates the status of the datsource. The data sources configured in CUIC application can go offline due to various reasons. The value can be, 'online' The data source is connected and it is online. 'offline' The data source is disconnected and it is offline. 'unknown' The data source connectivity status is unknown.")
_CuicDatasourceHost_Type = SnmpAdminString
_CuicDatasourceHost_Object = MibTableColumn
cuicDatasourceHost = _CuicDatasourceHost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 7, 1, 4),
    _CuicDatasourceHost_Type()
)
cuicDatasourceHost.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicDatasourceHost.setStatus("current")
if mibBuilder.loadTexts:
    cuicDatasourceHost.setDescription("This object indicates the host name of database server.")


class _CuicDatasourceType_Type(Integer32):
    """Custom type cuicDatasourceType based on Integer32"""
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
          ("mssql", 2),
          ("informix", 3))
    )


_CuicDatasourceType_Type.__name__ = "Integer32"
_CuicDatasourceType_Object = MibTableColumn
cuicDatasourceType = _CuicDatasourceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 7, 1, 5),
    _CuicDatasourceType_Type()
)
cuicDatasourceType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicDatasourceType.setStatus("current")
if mibBuilder.loadTexts:
    cuicDatasourceType.setDescription("This object indicates the vendor name. CUIC can support different vendor data sources like MSSQL,IBM Informix etc.")
_CuicSecurityTable_Object = MibTable
cuicSecurityTable = _CuicSecurityTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 8)
)
if mibBuilder.loadTexts:
    cuicSecurityTable.setStatus("current")
if mibBuilder.loadTexts:
    cuicSecurityTable.setDescription("This table contains a list of CUIC server's security information. CUIC application is a multiuser system. There can be many number of users and groups configured. This table gives information about users and groups.")
_CuicSecurityEntry_Object = MibTableRow
cuicSecurityEntry = _CuicSecurityEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 8, 1)
)
cuicSecurityEntry.setIndexNames(
    (0, "CISCO-CUICAPPS-MIB", "cuicSecurityIndex"),
)
if mibBuilder.loadTexts:
    cuicSecurityEntry.setStatus("current")
if mibBuilder.loadTexts:
    cuicSecurityEntry.setDescription("An entry in this table describes user and group information of a CUIC server in this cluster. A row will be created in this table, whenever a new server is being added to this cluster. And a row will be deleted when a server is being removed from this cluster.")
_CuicSecurityIndex_Type = CuicSubsystemId
_CuicSecurityIndex_Object = MibTableColumn
cuicSecurityIndex = _CuicSecurityIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 8, 1, 1),
    _CuicSecurityIndex_Type()
)
cuicSecurityIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cuicSecurityIndex.setStatus("current")
if mibBuilder.loadTexts:
    cuicSecurityIndex.setDescription("This object indicates the sub-system identifier assigned to the CUIC reporting component.")
_CuicSecurityUsersConfigured_Type = Gauge32
_CuicSecurityUsersConfigured_Object = MibTableColumn
cuicSecurityUsersConfigured = _CuicSecurityUsersConfigured_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 8, 1, 2),
    _CuicSecurityUsersConfigured_Type()
)
cuicSecurityUsersConfigured.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicSecurityUsersConfigured.setStatus("current")
if mibBuilder.loadTexts:
    cuicSecurityUsersConfigured.setUnits("users")
if mibBuilder.loadTexts:
    cuicSecurityUsersConfigured.setDescription("This object indicates number of users configured to access CUIC application.")
_CuicSecurityUsersLoggedIn_Type = Gauge32
_CuicSecurityUsersLoggedIn_Object = MibTableColumn
cuicSecurityUsersLoggedIn = _CuicSecurityUsersLoggedIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 8, 1, 3),
    _CuicSecurityUsersLoggedIn_Type()
)
cuicSecurityUsersLoggedIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicSecurityUsersLoggedIn.setStatus("current")
if mibBuilder.loadTexts:
    cuicSecurityUsersLoggedIn.setUnits("users")
if mibBuilder.loadTexts:
    cuicSecurityUsersLoggedIn.setDescription("This object indicates the number of users currently logged in.")
_CuicSecurityLoginFailedAttempts_Type = Counter32
_CuicSecurityLoginFailedAttempts_Object = MibTableColumn
cuicSecurityLoginFailedAttempts = _CuicSecurityLoginFailedAttempts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 8, 1, 4),
    _CuicSecurityLoginFailedAttempts_Type()
)
cuicSecurityLoginFailedAttempts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicSecurityLoginFailedAttempts.setStatus("current")
if mibBuilder.loadTexts:
    cuicSecurityLoginFailedAttempts.setDescription("This object indicates the number of rejected login attempts.")
_CuicSecurityGroupsConfigured_Type = Gauge32
_CuicSecurityGroupsConfigured_Object = MibTableColumn
cuicSecurityGroupsConfigured = _CuicSecurityGroupsConfigured_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 8, 1, 5),
    _CuicSecurityGroupsConfigured_Type()
)
cuicSecurityGroupsConfigured.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicSecurityGroupsConfigured.setStatus("current")
if mibBuilder.loadTexts:
    cuicSecurityGroupsConfigured.setUnits("groups")
if mibBuilder.loadTexts:
    cuicSecurityGroupsConfigured.setDescription("This object indicates the overall number of groups configured on this server. There can be different groups with various privileges; Like Admin, Restricted, Designer etc. Each group can share objects like Reports, Report Definition etc.")
_CuicThreadPoolInfo_ObjectIdentity = ObjectIdentity
cuicThreadPoolInfo = _CuicThreadPoolInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 9)
)
_CuicThreadsMaxAvailable_Type = Gauge32
_CuicThreadsMaxAvailable_Object = MibScalar
cuicThreadsMaxAvailable = _CuicThreadsMaxAvailable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 9, 1),
    _CuicThreadsMaxAvailable_Type()
)
cuicThreadsMaxAvailable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicThreadsMaxAvailable.setStatus("current")
if mibBuilder.loadTexts:
    cuicThreadsMaxAvailable.setUnits("threads")
if mibBuilder.loadTexts:
    cuicThreadsMaxAvailable.setDescription("This object indicates the maximum number of threads available to the CUIC web server's thread pool manager.")
_CuicThreadsRunning_Type = Gauge32
_CuicThreadsRunning_Object = MibScalar
cuicThreadsRunning = _CuicThreadsRunning_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 9, 2),
    _CuicThreadsRunning_Type()
)
cuicThreadsRunning.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicThreadsRunning.setStatus("current")
if mibBuilder.loadTexts:
    cuicThreadsRunning.setUnits("threads")
if mibBuilder.loadTexts:
    cuicThreadsRunning.setDescription("This object indicates the number of threads that are currently running tasks. This counter is useful in monitoring performance of the server. If the number of threads is close to maximum available, then next reporting request will have to wait till a thread becomes free.")
_CuicQueuedTasks_Type = Gauge32
_CuicQueuedTasks_Object = MibScalar
cuicQueuedTasks = _CuicQueuedTasks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 9, 3),
    _CuicQueuedTasks_Type()
)
cuicQueuedTasks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicQueuedTasks.setStatus("current")
if mibBuilder.loadTexts:
    cuicQueuedTasks.setUnits("tasks")
if mibBuilder.loadTexts:
    cuicQueuedTasks.setDescription("This object indicates the number of queued tasks. A task is a job, performed by one or more thread.")
_CuicQueuedTasksMax_Type = Gauge32
_CuicQueuedTasksMax_Object = MibScalar
cuicQueuedTasksMax = _CuicQueuedTasksMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 9, 4),
    _CuicQueuedTasksMax_Type()
)
cuicQueuedTasksMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicQueuedTasksMax.setStatus("current")
if mibBuilder.loadTexts:
    cuicQueuedTasksMax.setUnits("tasks")
if mibBuilder.loadTexts:
    cuicQueuedTasksMax.setDescription("This object indicates the maximum number of queued tasks.")
_CuicEnvInfo_ObjectIdentity = ObjectIdentity
cuicEnvInfo = _CuicEnvInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 10)
)
_CuicWaErrors_Type = Counter32
_CuicWaErrors_Object = MibScalar
cuicWaErrors = _CuicWaErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 10, 1),
    _CuicWaErrors_Type()
)
cuicWaErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicWaErrors.setStatus("current")
if mibBuilder.loadTexts:
    cuicWaErrors.setUnits("errors")
if mibBuilder.loadTexts:
    cuicWaErrors.setDescription("This object indicates the total number of HTTP errors (for example, 401 Unauthorized) encountered by a CUIC-related web application.")
_CuicWaSessionsActive_Type = Gauge32
_CuicWaSessionsActive_Object = MibScalar
cuicWaSessionsActive = _CuicWaSessionsActive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 10, 2),
    _CuicWaSessionsActive_Type()
)
cuicWaSessionsActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicWaSessionsActive.setStatus("current")
if mibBuilder.loadTexts:
    cuicWaSessionsActive.setUnits("sessions")
if mibBuilder.loadTexts:
    cuicWaSessionsActive.setDescription("This object indicates the number of currently active (in use) sessions the web application currently has")


class _CuicJvmPercentCPUTime_Type(Gauge32):
    """Custom type cuicJvmPercentCPUTime based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CuicJvmPercentCPUTime_Type.__name__ = "Gauge32"
_CuicJvmPercentCPUTime_Object = MibScalar
cuicJvmPercentCPUTime = _CuicJvmPercentCPUTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 10, 3),
    _CuicJvmPercentCPUTime_Type()
)
cuicJvmPercentCPUTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicJvmPercentCPUTime.setStatus("current")
if mibBuilder.loadTexts:
    cuicJvmPercentCPUTime.setUnits("percent")
if mibBuilder.loadTexts:
    cuicJvmPercentCPUTime.setDescription("This object indicates the percentage of CPU utilized by the Tomcat JVM. This object is for the CUIC Tomcat JVM object.")
_CuicJvmMemoryFree_Type = Gauge32
_CuicJvmMemoryFree_Object = MibScalar
cuicJvmMemoryFree = _CuicJvmMemoryFree_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 10, 4),
    _CuicJvmMemoryFree_Type()
)
cuicJvmMemoryFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicJvmMemoryFree.setStatus("current")
if mibBuilder.loadTexts:
    cuicJvmMemoryFree.setUnits("kilo bytes")
if mibBuilder.loadTexts:
    cuicJvmMemoryFree.setDescription("This object indicates the amount of free dynamic memory in the CUIC Tomcat Java Virtual Machine.")
_CuicJvmMemoryTotal_Type = Gauge32
_CuicJvmMemoryTotal_Object = MibScalar
cuicJvmMemoryTotal = _CuicJvmMemoryTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 10, 5),
    _CuicJvmMemoryTotal_Type()
)
cuicJvmMemoryTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicJvmMemoryTotal.setStatus("current")
if mibBuilder.loadTexts:
    cuicJvmMemoryTotal.setUnits("kilo bytes")
if mibBuilder.loadTexts:
    cuicJvmMemoryTotal.setDescription("This object indicates the Tomcat Java Virtual Machine current total dynamic memory including free and in-use memory.")
_CuicJvmMemoryMax_Type = Gauge32
_CuicJvmMemoryMax_Object = MibScalar
cuicJvmMemoryMax = _CuicJvmMemoryMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 10, 6),
    _CuicJvmMemoryMax_Type()
)
cuicJvmMemoryMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicJvmMemoryMax.setStatus("current")
if mibBuilder.loadTexts:
    cuicJvmMemoryMax.setUnits("kilo bytes")
if mibBuilder.loadTexts:
    cuicJvmMemoryMax.setDescription("This object indicates the CUIC Tomcat Java Virtual Machine maximum dynamic size.")
_CuicTomcatThreadsBusy_Type = Gauge32
_CuicTomcatThreadsBusy_Object = MibScalar
cuicTomcatThreadsBusy = _CuicTomcatThreadsBusy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 10, 7),
    _CuicTomcatThreadsBusy_Type()
)
cuicTomcatThreadsBusy.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicTomcatThreadsBusy.setStatus("current")
if mibBuilder.loadTexts:
    cuicTomcatThreadsBusy.setUnits("threads")
if mibBuilder.loadTexts:
    cuicTomcatThreadsBusy.setDescription("This object indicates the CUIC Tomcat Connector's current number of busy/in-use request processing threads.")
_CuicTomcatThreadsTotal_Type = Gauge32
_CuicTomcatThreadsTotal_Object = MibScalar
cuicTomcatThreadsTotal = _CuicTomcatThreadsTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 10, 8),
    _CuicTomcatThreadsTotal_Type()
)
cuicTomcatThreadsTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicTomcatThreadsTotal.setStatus("current")
if mibBuilder.loadTexts:
    cuicTomcatThreadsTotal.setUnits("threads")
if mibBuilder.loadTexts:
    cuicTomcatThreadsTotal.setDescription("This object indicates the CUIC tomcat Connector's current total number of request processing threads, including available and in-use threads.")
_CuicTomcatThreadsMax_Type = Gauge32
_CuicTomcatThreadsMax_Object = MibScalar
cuicTomcatThreadsMax = _CuicTomcatThreadsMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 10, 9),
    _CuicTomcatThreadsMax_Type()
)
cuicTomcatThreadsMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuicTomcatThreadsMax.setStatus("current")
if mibBuilder.loadTexts:
    cuicTomcatThreadsMax.setUnits("threads")
if mibBuilder.loadTexts:
    cuicTomcatThreadsMax.setDescription("This object indicates the Connector maximum number of request processing threads. Each incoming request on a CUIC -related web page requires a thread for the duration of that request. If more simultaneous requests are received than can be handled by the currently available request processing threads, additional threads will be created up to the configured maximum shown in this counter.")
_CuicNotificationInfo_ObjectIdentity = ObjectIdentity
cuicNotificationInfo = _CuicNotificationInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 11)
)
_CuicEventId_Type = Unsigned32
_CuicEventId_Object = MibScalar
cuicEventId = _CuicEventId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 11, 1),
    _CuicEventId_Type()
)
cuicEventId.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cuicEventId.setStatus("current")
if mibBuilder.loadTexts:
    cuicEventId.setDescription("The event ID is the unique notification message identifier that is assigned by the CUIC application. This identifier is unique for each different notification but consistent for each instance of the same notification. This id can be used to correlate raise and clear notification.")
_CuicEventHostName_Type = SnmpAdminString
_CuicEventHostName_Object = MibScalar
cuicEventHostName = _CuicEventHostName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 11, 2),
    _CuicEventHostName_Type()
)
cuicEventHostName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cuicEventHostName.setStatus("current")
if mibBuilder.loadTexts:
    cuicEventHostName.setDescription("The event host name object specifies the host name or the fully qualified domain name of the CUIC server from which this event originated.")
_CuicEventAppName_Type = SnmpAdminString
_CuicEventAppName_Object = MibScalar
cuicEventAppName = _CuicEventAppName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 11, 3),
    _CuicEventAppName_Type()
)
cuicEventAppName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cuicEventAppName.setStatus("current")
if mibBuilder.loadTexts:
    cuicEventAppName.setDescription("The event application name object specifies the service-specific name of the functional service that generated this notification.")
_CuicEventName_Type = SnmpAdminString
_CuicEventName_Object = MibScalar
cuicEventName = _CuicEventName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 11, 4),
    _CuicEventName_Type()
)
cuicEventName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cuicEventName.setStatus("current")
if mibBuilder.loadTexts:
    cuicEventName.setDescription("The event name object specifies the service-specific name of the CUIC service notification message. The object value is used to group and correlate similar notifications.")


class _CuicEventState_Type(Integer32):
    """Custom type cuicEventState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("raise", 1),
          ("clear", 2))
    )


_CuicEventState_Type.__name__ = "Integer32"
_CuicEventState_Object = MibScalar
cuicEventState = _CuicEventState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 11, 5),
    _CuicEventState_Type()
)
cuicEventState.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cuicEventState.setStatus("current")
if mibBuilder.loadTexts:
    cuicEventState.setDescription("The event state object identifies the state (not to be confused with severity) of the notification and potentially the current state of the functional component that generated the notification. The possible states are: 'raise': A raise state identifies a notification received as a result of a health-impacting condition, such as a process failure. A subsequent clear state notification will follow when the error condition is resolved. 'clear': The clear state indicates that the condition which generated a previous raise notification has been resolved.")


class _CuicEventSeverity_Type(Integer32):
    """Custom type cuicEventSeverity based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8)
        )
    )
    namedValues = NamedValues(
        *(("emergency", 1),
          ("alert", 2),
          ("critical", 3),
          ("error", 4),
          ("warning", 5),
          ("notice", 6),
          ("informational", 7),
          ("debug", 8))
    )


_CuicEventSeverity_Type.__name__ = "Integer32"
_CuicEventSeverity_Object = MibScalar
cuicEventSeverity = _CuicEventSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 11, 6),
    _CuicEventSeverity_Type()
)
cuicEventSeverity.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cuicEventSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cuicEventSeverity.setDescription("The event severity object indicates the severity level of this notification. The severity levels are: 'emergency': The notification indicates that a devastating failure has occurred; the system or service is unusable. Immediate operator intervention is required. 'alert': The notification indicates that a devastating failure is imminent that will render the system unusable. Immediate operator attention is necessary. 'critical': The notification indicates that a service impacting failure is likely to occur soon; an error has occurred that was not appropriately handled by the system. Operator attention is needed as soon as possible. 'error': The notification contains important operational state information and may indicate that the system has experienced a temporary impairment or an error that was appropriately handled by the system. An operator should review the notification soon to determine if action is needed. 'warning': The notification contains important operational state information that may be a precursor to an error occurrence. An operator should review the notification soon to determine if action is needed. 'notice': The notification contains health or operational state information that may be pertinent to the health of the system but does not require the attention of the administrator at this time. 'informational': The notification contains interesting system-level information that is valuable to an administrator, however, the event itself does not indicate a failure or impairment condition. 'debug': The notification provides supplemental information that may be beneficial toward diagnosing or resolving a problem but does not in itself provide operational health status.")
_CuicEventTimestamp_Type = DateAndTime
_CuicEventTimestamp_Object = MibScalar
cuicEventTimestamp = _CuicEventTimestamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 11, 7),
    _CuicEventTimestamp_Type()
)
cuicEventTimestamp.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cuicEventTimestamp.setStatus("current")
if mibBuilder.loadTexts:
    cuicEventTimestamp.setDescription("The event time stamp object specifies the date and time that the notification was generated on the originating device.")
_CuicEventText_Type = SnmpAdminString
_CuicEventText_Object = MibScalar
cuicEventText = _CuicEventText_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 1, 11, 8),
    _CuicEventText_Type()
)
cuicEventText.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cuicEventText.setStatus("current")
if mibBuilder.loadTexts:
    cuicEventText.setDescription("The event text is the full text of the notification. This text includes a description of the event that was generated, component state information and potentially a brief description of administrative action that may be necessary to correct the condition that caused the event to occur.")
_CiscoCuicappsMIBConform_ObjectIdentity = ObjectIdentity
ciscoCuicappsMIBConform = _CiscoCuicappsMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 2)
)
_CiscoCuicappsMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoCuicappsMIBCompliances = _CiscoCuicappsMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 2, 1)
)
_CiscoCuicappsMIBGroups_ObjectIdentity = ObjectIdentity
ciscoCuicappsMIBGroups = _CiscoCuicappsMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 2, 2)
)

# Managed Objects groups

cuicGeneralInfoTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 2, 2, 1)
)
cuicGeneralInfoTableGroup.setObjects(
      *(("CISCO-CUICAPPS-MIB", "cuicGeneralInfoServerName"),
        ("CISCO-CUICAPPS-MIB", "cuicGeneralInfoServerDescription"),
        ("CISCO-CUICAPPS-MIB", "cuicGeneralInfoVersion"),
        ("CISCO-CUICAPPS-MIB", "cuicGeneralInfoStartTime"),
        ("CISCO-CUICAPPS-MIB", "cuicGeneralInfoTimeZoneName"),
        ("CISCO-CUICAPPS-MIB", "cuicGeneralInfoSystemStatus"),
        ("CISCO-CUICAPPS-MIB", "cuicGeneralInfoOpsConsoleURL"),
        ("CISCO-CUICAPPS-MIB", "cuicGeneralInfoEnableNotifications"))
)
if mibBuilder.loadTexts:
    cuicGeneralInfoTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    cuicGeneralInfoTableGroup.setDescription("The general info group defines the general CUIC objects. All servers will populate these objects.")

cuicLicenseInfoTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 2, 2, 2)
)
cuicLicenseInfoTableGroup.setObjects(
      *(("CISCO-CUICAPPS-MIB", "cuicLicenseInfoType"),
        ("CISCO-CUICAPPS-MIB", "cuicLicenseInfoStartTime"),
        ("CISCO-CUICAPPS-MIB", "cuicLicenseInfoExpirationTime"),
        ("CISCO-CUICAPPS-MIB", "cuicLicenseInfoHost"))
)
if mibBuilder.loadTexts:
    cuicLicenseInfoTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    cuicLicenseInfoTableGroup.setDescription("The licensing information group defines the set of objects for the licensing system. All CUIC servers will populate these objects.")

cuicReportingTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 2, 2, 3)
)
cuicReportingTableGroup.setObjects(
      *(("CISCO-CUICAPPS-MIB", "cuicReportingDataSourceCount"),
        ("CISCO-CUICAPPS-MIB", "cuicReportingEngineStatus"),
        ("CISCO-CUICAPPS-MIB", "cuicReportingHistoricalReportDefinitionCount"),
        ("CISCO-CUICAPPS-MIB", "cuicReportingRealTimeReportDefinitionCount"),
        ("CISCO-CUICAPPS-MIB", "cuicReportingHistoricalReportRunning"),
        ("CISCO-CUICAPPS-MIB", "cuicReportingHistoricalReportWaiting"),
        ("CISCO-CUICAPPS-MIB", "cuicReportingTotalKickedOffHistoricalReports"),
        ("CISCO-CUICAPPS-MIB", "cuicReportingRealTimeReportRunning"),
        ("CISCO-CUICAPPS-MIB", "cuicReportingTotalKickedOffRealTimeReports"),
        ("CISCO-CUICAPPS-MIB", "cuicReportingRealTimeReportWaiting"))
)
if mibBuilder.loadTexts:
    cuicReportingTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    cuicReportingTableGroup.setDescription("The reporting group defines the set of objects for the reporting service. All CUIC servers populate these objects.")

cuicReportSchedulerTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 2, 2, 4)
)
cuicReportSchedulerTableGroup.setObjects(
      *(("CISCO-CUICAPPS-MIB", "cuicSchedulerStatus"),
        ("CISCO-CUICAPPS-MIB", "cuicSchedulerEmailServerStatus"),
        ("CISCO-CUICAPPS-MIB", "cuicSchedulerJobsCompletedCount"),
        ("CISCO-CUICAPPS-MIB", "cuicSchedulerJobsRunningCount"),
        ("CISCO-CUICAPPS-MIB", "cuicSchedulerJobsFailedCount"))
)
if mibBuilder.loadTexts:
    cuicReportSchedulerTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    cuicReportSchedulerTableGroup.setDescription("The reporting scheduler group defines the set of objects for the report scheduler component. All CUIC servers populate these objects.")

cuicDbInfoTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 2, 2, 5)
)
cuicDbInfoTableGroup.setObjects(
      *(("CISCO-CUICAPPS-MIB", "cuicDbInfoStatus"),
        ("CISCO-CUICAPPS-MIB", "cuicDbInfoReplicationStatus"),
        ("CISCO-CUICAPPS-MIB", "cuicDbInfoTmpSpaceUsed"),
        ("CISCO-CUICAPPS-MIB", "cuicDbInfoSpaceUsed"))
)
if mibBuilder.loadTexts:
    cuicDbInfoTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    cuicDbInfoTableGroup.setDescription("The db info group defines the set of objects for the database service. All CUIC servers populate these objects.")

cuicClusterInfoTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 2, 2, 6)
)
cuicClusterInfoTableGroup.setObjects(
      *(("CISCO-CUICAPPS-MIB", "cuicClusterName"),
        ("CISCO-CUICAPPS-MIB", "cuicClusterServerCount"),
        ("CISCO-CUICAPPS-MIB", "cuicClusterFirstNodeName"))
)
if mibBuilder.loadTexts:
    cuicClusterInfoTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    cuicClusterInfoTableGroup.setDescription("The cluster info group defines the set of objects for the CUIC cluster. All CUIC servers populate these objects.")

cuicDatasourceInfoTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 2, 2, 7)
)
cuicDatasourceInfoTableGroup.setObjects(
      *(("CISCO-CUICAPPS-MIB", "cuicDatasourceName"),
        ("CISCO-CUICAPPS-MIB", "cuicDatasourceStatus"),
        ("CISCO-CUICAPPS-MIB", "cuicDatasourceHost"),
        ("CISCO-CUICAPPS-MIB", "cuicDatasourceType"))
)
if mibBuilder.loadTexts:
    cuicDatasourceInfoTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    cuicDatasourceInfoTableGroup.setDescription("The data source info group defines the data source related objects. All CUIC servers populate these objects.")

cuicSecurityTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 2, 2, 8)
)
cuicSecurityTableGroup.setObjects(
      *(("CISCO-CUICAPPS-MIB", "cuicSecurityUsersConfigured"),
        ("CISCO-CUICAPPS-MIB", "cuicSecurityUsersLoggedIn"),
        ("CISCO-CUICAPPS-MIB", "cuicSecurityLoginFailedAttempts"),
        ("CISCO-CUICAPPS-MIB", "cuicSecurityGroupsConfigured"))
)
if mibBuilder.loadTexts:
    cuicSecurityTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    cuicSecurityTableGroup.setDescription("The security group defines the set of objects related to users and groups. All CUIC servers populate these objects.")

cuicNotificationInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 2, 2, 9)
)
cuicNotificationInfoGroup.setObjects(
      *(("CISCO-CUICAPPS-MIB", "cuicEventId"),
        ("CISCO-CUICAPPS-MIB", "cuicEventHostName"),
        ("CISCO-CUICAPPS-MIB", "cuicEventAppName"),
        ("CISCO-CUICAPPS-MIB", "cuicEventName"),
        ("CISCO-CUICAPPS-MIB", "cuicEventState"),
        ("CISCO-CUICAPPS-MIB", "cuicEventSeverity"),
        ("CISCO-CUICAPPS-MIB", "cuicEventTimestamp"),
        ("CISCO-CUICAPPS-MIB", "cuicEventText"))
)
if mibBuilder.loadTexts:
    cuicNotificationInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cuicNotificationInfoGroup.setDescription("This group defines the set of Notification objects for CUIC.")

cuicThreadPoolInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 2, 2, 11)
)
cuicThreadPoolInfoGroup.setObjects(
      *(("CISCO-CUICAPPS-MIB", "cuicThreadsMaxAvailable"),
        ("CISCO-CUICAPPS-MIB", "cuicThreadsRunning"),
        ("CISCO-CUICAPPS-MIB", "cuicQueuedTasks"),
        ("CISCO-CUICAPPS-MIB", "cuicQueuedTasksMax"))
)
if mibBuilder.loadTexts:
    cuicThreadPoolInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cuicThreadPoolInfoGroup.setDescription("The thread pool information group defines the set of objects for the CUIC reporting engine thread pool. All servers will populate these objects.")

cuicEnvInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 2, 2, 12)
)
cuicEnvInfoGroup.setObjects(
      *(("CISCO-CUICAPPS-MIB", "cuicWaErrors"),
        ("CISCO-CUICAPPS-MIB", "cuicWaSessionsActive"),
        ("CISCO-CUICAPPS-MIB", "cuicJvmPercentCPUTime"),
        ("CISCO-CUICAPPS-MIB", "cuicJvmMemoryFree"),
        ("CISCO-CUICAPPS-MIB", "cuicJvmMemoryTotal"),
        ("CISCO-CUICAPPS-MIB", "cuicJvmMemoryMax"),
        ("CISCO-CUICAPPS-MIB", "cuicTomcatThreadsBusy"),
        ("CISCO-CUICAPPS-MIB", "cuicTomcatThreadsTotal"),
        ("CISCO-CUICAPPS-MIB", "cuicTomcatThreadsMax"))
)
if mibBuilder.loadTexts:
    cuicEnvInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cuicEnvInfoGroup.setDescription("The EnvInfo group defines the set of objects for the Runtime tomcat info. All servers will populate these objects.")


# Notification objects

ciscoCuicappsMIBEvent = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 0, 1)
)
ciscoCuicappsMIBEvent.setObjects(
      *(("CISCO-CUICAPPS-MIB", "cuicEventId"),
        ("CISCO-CUICAPPS-MIB", "cuicEventHostName"),
        ("CISCO-CUICAPPS-MIB", "cuicEventAppName"),
        ("CISCO-CUICAPPS-MIB", "cuicEventName"),
        ("CISCO-CUICAPPS-MIB", "cuicEventState"),
        ("CISCO-CUICAPPS-MIB", "cuicEventSeverity"),
        ("CISCO-CUICAPPS-MIB", "cuicEventTimestamp"),
        ("CISCO-CUICAPPS-MIB", "cuicEventText"))
)
if mibBuilder.loadTexts:
    ciscoCuicappsMIBEvent.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCuicappsMIBEvent.setDescription("This notification indicates an unusual condition occur that potentially, can affect the functioning of a service in CUIC. Notification describes the operation state information of a service when such service impacting conditions occur. Notification is sent by a functional service of the CUIC application.")


# Notifications groups

ciscoCuicappsMIBEventGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 2, 2, 10)
)
ciscoCuicappsMIBEventGroup.setObjects(
    ("CISCO-CUICAPPS-MIB", "ciscoCuicappsMIBEvent")
)
if mibBuilder.loadTexts:
    ciscoCuicappsMIBEventGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCuicappsMIBEventGroup.setDescription("This group defines the notification types defined in this MIB.")


# Agent capabilities


# Module compliance

ciscoCuicAppsMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 718, 2, 1, 1)
)
ciscoCuicAppsMIBCompliance.setObjects(
      *(("CISCO-CUICAPPS-MIB", "cuicGeneralInfoTableGroup"),
        ("CISCO-CUICAPPS-MIB", "cuicLicenseInfoTableGroup"),
        ("CISCO-CUICAPPS-MIB", "cuicReportingTableGroup"),
        ("CISCO-CUICAPPS-MIB", "cuicReportSchedulerTableGroup"),
        ("CISCO-CUICAPPS-MIB", "cuicDbInfoTableGroup"),
        ("CISCO-CUICAPPS-MIB", "cuicClusterInfoTableGroup"),
        ("CISCO-CUICAPPS-MIB", "cuicDatasourceInfoTableGroup"),
        ("CISCO-CUICAPPS-MIB", "cuicSecurityTableGroup"),
        ("CISCO-CUICAPPS-MIB", "cuicNotificationInfoGroup"),
        ("CISCO-CUICAPPS-MIB", "ciscoCuicappsMIBEventGroup"),
        ("CISCO-CUICAPPS-MIB", "cuicThreadPoolInfoGroup"),
        ("CISCO-CUICAPPS-MIB", "cuicEnvInfoGroup"))
)
if mibBuilder.loadTexts:
    ciscoCuicAppsMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCuicAppsMIBCompliance.setDescription("This object is the compliance statement for entities which implement the Cisco CUIC Apps MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CUICAPPS-MIB",
    **{"CuicServiceStatus": CuicServiceStatus,
       "CuicSubsystemId": CuicSubsystemId,
       "ciscoCuicappsMIB": ciscoCuicappsMIB,
       "ciscoCuicappsMIBNotifs": ciscoCuicappsMIBNotifs,
       "ciscoCuicappsMIBEvent": ciscoCuicappsMIBEvent,
       "ciscoCuicappsMIBObjects": ciscoCuicappsMIBObjects,
       "cuicGeneralInfoTable": cuicGeneralInfoTable,
       "cuicGeneralInfoEntry": cuicGeneralInfoEntry,
       "cuicGeneralInfoIndex": cuicGeneralInfoIndex,
       "cuicGeneralInfoServerName": cuicGeneralInfoServerName,
       "cuicGeneralInfoServerDescription": cuicGeneralInfoServerDescription,
       "cuicGeneralInfoVersion": cuicGeneralInfoVersion,
       "cuicGeneralInfoStartTime": cuicGeneralInfoStartTime,
       "cuicGeneralInfoTimeZoneName": cuicGeneralInfoTimeZoneName,
       "cuicGeneralInfoSystemStatus": cuicGeneralInfoSystemStatus,
       "cuicGeneralInfoOpsConsoleURL": cuicGeneralInfoOpsConsoleURL,
       "cuicGeneralInfoEnableNotifications": cuicGeneralInfoEnableNotifications,
       "cuicLicenseInfoTable": cuicLicenseInfoTable,
       "cuicLicenseInfoEntry": cuicLicenseInfoEntry,
       "cuicLicenseInfoIndex": cuicLicenseInfoIndex,
       "cuicLicenseInfoType": cuicLicenseInfoType,
       "cuicLicenseInfoStartTime": cuicLicenseInfoStartTime,
       "cuicLicenseInfoExpirationTime": cuicLicenseInfoExpirationTime,
       "cuicLicenseInfoHost": cuicLicenseInfoHost,
       "cuicReportingTable": cuicReportingTable,
       "cuicReportingEntry": cuicReportingEntry,
       "cuicReportingIndex": cuicReportingIndex,
       "cuicReportingDataSourceCount": cuicReportingDataSourceCount,
       "cuicReportingEngineStatus": cuicReportingEngineStatus,
       "cuicReportingHistoricalReportDefinitionCount": cuicReportingHistoricalReportDefinitionCount,
       "cuicReportingRealTimeReportDefinitionCount": cuicReportingRealTimeReportDefinitionCount,
       "cuicReportingHistoricalReportRunning": cuicReportingHistoricalReportRunning,
       "cuicReportingHistoricalReportWaiting": cuicReportingHistoricalReportWaiting,
       "cuicReportingTotalKickedOffHistoricalReports": cuicReportingTotalKickedOffHistoricalReports,
       "cuicReportingRealTimeReportRunning": cuicReportingRealTimeReportRunning,
       "cuicReportingTotalKickedOffRealTimeReports": cuicReportingTotalKickedOffRealTimeReports,
       "cuicReportingRealTimeReportWaiting": cuicReportingRealTimeReportWaiting,
       "cuicSchedulerTable": cuicSchedulerTable,
       "cuicSchedulerEntry": cuicSchedulerEntry,
       "cuicSchedulerIndex": cuicSchedulerIndex,
       "cuicSchedulerStatus": cuicSchedulerStatus,
       "cuicSchedulerEmailServerStatus": cuicSchedulerEmailServerStatus,
       "cuicSchedulerJobsCompletedCount": cuicSchedulerJobsCompletedCount,
       "cuicSchedulerJobsRunningCount": cuicSchedulerJobsRunningCount,
       "cuicSchedulerJobsFailedCount": cuicSchedulerJobsFailedCount,
       "cuicDbInfoTable": cuicDbInfoTable,
       "cuicDbInfoEntry": cuicDbInfoEntry,
       "cuicDbInfoIndex": cuicDbInfoIndex,
       "cuicDbInfoStatus": cuicDbInfoStatus,
       "cuicDbInfoReplicationStatus": cuicDbInfoReplicationStatus,
       "cuicDbInfoTmpSpaceUsed": cuicDbInfoTmpSpaceUsed,
       "cuicDbInfoSpaceUsed": cuicDbInfoSpaceUsed,
       "cuicClusterTable": cuicClusterTable,
       "cuicClusterEntry": cuicClusterEntry,
       "cuicClusterIndex": cuicClusterIndex,
       "cuicClusterName": cuicClusterName,
       "cuicClusterServerCount": cuicClusterServerCount,
       "cuicClusterFirstNodeName": cuicClusterFirstNodeName,
       "cuicDatasourceTable": cuicDatasourceTable,
       "cuicDatasourceEntry": cuicDatasourceEntry,
       "cuicDatasourceIndex": cuicDatasourceIndex,
       "cuicDatasourceName": cuicDatasourceName,
       "cuicDatasourceStatus": cuicDatasourceStatus,
       "cuicDatasourceHost": cuicDatasourceHost,
       "cuicDatasourceType": cuicDatasourceType,
       "cuicSecurityTable": cuicSecurityTable,
       "cuicSecurityEntry": cuicSecurityEntry,
       "cuicSecurityIndex": cuicSecurityIndex,
       "cuicSecurityUsersConfigured": cuicSecurityUsersConfigured,
       "cuicSecurityUsersLoggedIn": cuicSecurityUsersLoggedIn,
       "cuicSecurityLoginFailedAttempts": cuicSecurityLoginFailedAttempts,
       "cuicSecurityGroupsConfigured": cuicSecurityGroupsConfigured,
       "cuicThreadPoolInfo": cuicThreadPoolInfo,
       "cuicThreadsMaxAvailable": cuicThreadsMaxAvailable,
       "cuicThreadsRunning": cuicThreadsRunning,
       "cuicQueuedTasks": cuicQueuedTasks,
       "cuicQueuedTasksMax": cuicQueuedTasksMax,
       "cuicEnvInfo": cuicEnvInfo,
       "cuicWaErrors": cuicWaErrors,
       "cuicWaSessionsActive": cuicWaSessionsActive,
       "cuicJvmPercentCPUTime": cuicJvmPercentCPUTime,
       "cuicJvmMemoryFree": cuicJvmMemoryFree,
       "cuicJvmMemoryTotal": cuicJvmMemoryTotal,
       "cuicJvmMemoryMax": cuicJvmMemoryMax,
       "cuicTomcatThreadsBusy": cuicTomcatThreadsBusy,
       "cuicTomcatThreadsTotal": cuicTomcatThreadsTotal,
       "cuicTomcatThreadsMax": cuicTomcatThreadsMax,
       "cuicNotificationInfo": cuicNotificationInfo,
       "cuicEventId": cuicEventId,
       "cuicEventHostName": cuicEventHostName,
       "cuicEventAppName": cuicEventAppName,
       "cuicEventName": cuicEventName,
       "cuicEventState": cuicEventState,
       "cuicEventSeverity": cuicEventSeverity,
       "cuicEventTimestamp": cuicEventTimestamp,
       "cuicEventText": cuicEventText,
       "ciscoCuicappsMIBConform": ciscoCuicappsMIBConform,
       "ciscoCuicappsMIBCompliances": ciscoCuicappsMIBCompliances,
       "ciscoCuicAppsMIBCompliance": ciscoCuicAppsMIBCompliance,
       "ciscoCuicappsMIBGroups": ciscoCuicappsMIBGroups,
       "cuicGeneralInfoTableGroup": cuicGeneralInfoTableGroup,
       "cuicLicenseInfoTableGroup": cuicLicenseInfoTableGroup,
       "cuicReportingTableGroup": cuicReportingTableGroup,
       "cuicReportSchedulerTableGroup": cuicReportSchedulerTableGroup,
       "cuicDbInfoTableGroup": cuicDbInfoTableGroup,
       "cuicClusterInfoTableGroup": cuicClusterInfoTableGroup,
       "cuicDatasourceInfoTableGroup": cuicDatasourceInfoTableGroup,
       "cuicSecurityTableGroup": cuicSecurityTableGroup,
       "cuicNotificationInfoGroup": cuicNotificationInfoGroup,
       "ciscoCuicappsMIBEventGroup": ciscoCuicappsMIBEventGroup,
       "cuicThreadPoolInfoGroup": cuicThreadPoolInfoGroup,
       "cuicEnvInfoGroup": cuicEnvInfoGroup}
)
