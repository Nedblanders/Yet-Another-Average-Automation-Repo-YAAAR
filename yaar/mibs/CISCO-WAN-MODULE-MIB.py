# SNMP MIB module (CISCO-WAN-MODULE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-MODULE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:19:54 2026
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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoWanModuleMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 145)
)
if mibBuilder.loadTexts:
    ciscoWanModuleMIB.setRevisions(
        ("2002-09-11 00:00",
         "2001-07-20 00:00",
         "1999-10-22 00:00")
    )
if mibBuilder.loadTexts:
    ciscoWanModuleMIB.setLastUpdated("200209110000Z")
if mibBuilder.loadTexts:
    ciscoWanModuleMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoWanModuleMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoWanModuleMIB.setDescription("The MIB to configure Connection Specific parameters and statistics related information in a Service Module. The Service Module(SM) is defined as any Module which provides services such as ATM, Frame Relay or Voice in a Wide Area Network(WAN) switch.")


# Types definitions


# TEXTUAL-CONVENTIONS



class StatisticsLevel(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("notApplicable", 0),
          ("levelOne", 1),
          ("levelTwo", 2),
          ("levelThree", 3))
    )

    if mibBuilder.loadTexts:
        description = "Used to configure level statistics on service module. Statistic level on a module dictates the type and amount of statistics that is collected. There is a predefined set of statistics associated with each level and are enabled when a level is set. Also, setting statistics level to N will enable counters associated with levels N-1 through 1 as well. The valid values are notApplicable(0)- Statistics level is not applicable. levelOne(1) - Enables level one counters. levelTwo(2) - Enables level two and level one counters. levelThree(3) - Enables level one, level two and level three counters."


# MIB Managed Objects in the order of their OIDs

_CwmMIBObjects_ObjectIdentity = ObjectIdentity
cwmMIBObjects = _CwmMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 145, 1)
)
_CwmConfig_ObjectIdentity = ObjectIdentity
cwmConfig = _CwmConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 145, 1, 1)
)
_CwmConfigTable_Object = MibTable
cwmConfigTable = _CwmConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 145, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cwmConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cwmConfigTable.setDescription("This table contains objects required for configuring module specific parameters. These parameters may be related to the hardware specific parameters which can affect the ATM Connection characteristics.")
_CwmConfigEntry_Object = MibTableRow
cwmConfigEntry = _CwmConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 145, 1, 1, 1, 1)
)
cwmConfigEntry.setIndexNames(
    (0, "CISCO-WAN-MODULE-MIB", "cwmIndex"),
)
if mibBuilder.loadTexts:
    cwmConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwmConfigEntry.setDescription("Entry containing information for each module.")


class _CwmIndex_Type(Unsigned32):
    """Custom type cwmIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CwmIndex_Type.__name__ = "Unsigned32"
_CwmIndex_Object = MibTableColumn
cwmIndex = _CwmIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 145, 1, 1, 1, 1, 1),
    _CwmIndex_Type()
)
cwmIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwmIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwmIndex.setDescription("This object's value generally corresponds to the slot number where the module resides. However, system wide uniqueness is the only true requirement.")


class _CwmIngressSCTFileId_Type(Unsigned32):
    """Custom type cwmIngressSCTFileId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CwmIngressSCTFileId_Type.__name__ = "Unsigned32"
_CwmIngressSCTFileId_Object = MibTableColumn
cwmIngressSCTFileId = _CwmIngressSCTFileId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 145, 1, 1, 1, 1, 2),
    _CwmIngressSCTFileId_Type()
)
cwmIngressSCTFileId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwmIngressSCTFileId.setStatus("current")
if mibBuilder.loadTexts:
    cwmIngressSCTFileId.setDescription("The file ID of the Service Class Template(SCT) file. The SCT holds the connection specific parameters for this module in the ingress direction(From Network to the Switch). Terminologies used: SCT : Service Class Template The Service Class Template ( or Service Template or SCT ) provides a means for inferring extended parameters, which are generally platform-specific, from the set of standard ATM protocol parameters passed in VSI(Virtual Switch Interface) connection setup primitives. A set of Service Templates are available in a non-volatile storage and is downloaded onto each Service Module on power up. In general, SCTs contain two classes of data. One class consists of parameters necessary to establish a Virtual Connection (i.e. Per-VC) and includes entries such as UPC(Usage Parameter Control) actions, various bandwidth-related items, per-VC thresholds, and some hardware-specific items.The second class of data items includes those necessary to configure the associated Class-of-Service Buffers that provide the QoS support.")
_CwmIngressSCTFileName_Type = DisplayString
_CwmIngressSCTFileName_Object = MibTableColumn
cwmIngressSCTFileName = _CwmIngressSCTFileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 145, 1, 1, 1, 1, 3),
    _CwmIngressSCTFileName_Type()
)
cwmIngressSCTFileName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwmIngressSCTFileName.setStatus("current")
if mibBuilder.loadTexts:
    cwmIngressSCTFileName.setDescription("This variable contains the SCT filename. Write access is not required. The filename has cwmIngressSCTFileId value as the suffix. For example, the value SCT.INGR.13 for this object indicates 13 is the value of cwmIngressSCTFileId.")


class _CwmAutoLineDiagEnable_Type(Integer32):
    """Custom type cwmAutoLineDiagEnable based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enable", 1),
          ("disable", 2))
    )


_CwmAutoLineDiagEnable_Type.__name__ = "Integer32"
_CwmAutoLineDiagEnable_Object = MibTableColumn
cwmAutoLineDiagEnable = _CwmAutoLineDiagEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 145, 1, 1, 1, 1, 4),
    _CwmAutoLineDiagEnable_Type()
)
cwmAutoLineDiagEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwmAutoLineDiagEnable.setStatus("current")
if mibBuilder.loadTexts:
    cwmAutoLineDiagEnable.setDescription("This object enables/disables automatic diagnostic feature of physical lines on module. In case of a line alarm, enabling this feature temporarily suspends traffic in both direction and starts local loop-back testing. Disabling this feature will not effect the traffic in one direction while another direction is in alarm.")


class _CwmSCTFileVerCfg_Type(Unsigned32):
    """Custom type cwmSCTFileVerCfg based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CwmSCTFileVerCfg_Type.__name__ = "Unsigned32"
_CwmSCTFileVerCfg_Object = MibTableColumn
cwmSCTFileVerCfg = _CwmSCTFileVerCfg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 145, 1, 1, 1, 1, 5),
    _CwmSCTFileVerCfg_Type()
)
cwmSCTFileVerCfg.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwmSCTFileVerCfg.setStatus("current")
if mibBuilder.loadTexts:
    cwmSCTFileVerCfg.setDescription("The Configured version of the Service Class Template(SCT) file. This version applies to both the card SCT and the port SCT files in a service module. The port SCT files are specified while provisioning a port using the caviFileId field in the CISCO-WAN-VIRTUAL-IF-MIB.my MIB. The card SCT file is specifed in this MIB using the cwmIngressSCTFileName object. The configured version of the SCT does not take effect until the service module is rebooted. However, graceful invocation of a new SCT version can be achieved by using redundant service modules. The configured SCT version is first applied on a standby service module by rebooting it. When the standby reboots, it comes up with the configured SCT version. Thereafter a switchover can be performed, making the standby SM take over as active.")


class _CwmSCTFileVerOpr_Type(Unsigned32):
    """Custom type cwmSCTFileVerOpr based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CwmSCTFileVerOpr_Type.__name__ = "Unsigned32"
_CwmSCTFileVerOpr_Object = MibTableColumn
cwmSCTFileVerOpr = _CwmSCTFileVerOpr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 145, 1, 1, 1, 1, 6),
    _CwmSCTFileVerOpr_Type()
)
cwmSCTFileVerOpr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwmSCTFileVerOpr.setStatus("current")
if mibBuilder.loadTexts:
    cwmSCTFileVerOpr.setDescription("The operational version of the Service Class Template(SCT) file. This is sct version currently in use. The operational version could be different from the configured version (cwmSCTFileVerCfg), until the service module is rebooted.")


class _CwmUploadCounter_Type(Unsigned32):
    """Custom type cwmUploadCounter based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CwmUploadCounter_Type.__name__ = "Unsigned32"
_CwmUploadCounter_Object = MibTableColumn
cwmUploadCounter = _CwmUploadCounter_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 145, 1, 1, 1, 1, 7),
    _CwmUploadCounter_Type()
)
cwmUploadCounter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwmUploadCounter.setStatus("current")
if mibBuilder.loadTexts:
    cwmUploadCounter.setDescription("This counter is used by the management station to determine if any changes(other than ATM/FR connections) have been done on configuration of a card. The use of this object is implementation specific. This requires the NMS application saving the previous value of this object and compare it later for finding any changes in the card. The upload counter is incremented in, for instance: - any physical interface characteristics are modified. - any logical interface is added/deleted/modified. - any IMA Group/MFR bundle is added/deleted/modified. - any resource is added/deleted/modified on an interface. - any configuration changes are done(not specified above) which are not related to ATM/FR Connections (SPVCs for example).")
_CwmStatsConfig_ObjectIdentity = ObjectIdentity
cwmStatsConfig = _CwmStatsConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 145, 1, 2)
)
_CwmStatConfigTable_Object = MibTable
cwmStatConfigTable = _CwmStatConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 145, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cwmStatConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cwmStatConfigTable.setDescription("This table has objects required for configuring module statistic collection related parameters. The statistics related to interfaces and ATM Connections are stored in a file. The statistics file can be uploaded by NMS applications using file transfer protocols such as tftp or ftp. While current interval of data is being collected in memory, previous interval of data is uploaded by NMS. Each interval's data will overwrite the previous interval's data in the statistic file after the interval is over.")
_CwmStatConfigEntry_Object = MibTableRow
cwmStatConfigEntry = _CwmStatConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 145, 1, 2, 1, 1)
)
cwmStatConfigEntry.setIndexNames(
    (0, "CISCO-WAN-MODULE-MIB", "cwmIndex"),
)
if mibBuilder.loadTexts:
    cwmStatConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwmStatConfigEntry.setDescription("Entry containing statistics configuration information for the module.")


class _CwmStatBucketInterval_Type(Integer32):
    """Custom type cwmStatBucketInterval based on Integer32"""
    defaultValue = 15

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(5,
              10,
              15,
              20,
              30,
              60)
        )
    )
    namedValues = NamedValues(
        *(("five", 5),
          ("ten", 10),
          ("fifteen", 15),
          ("twenty", 20),
          ("thirty", 30),
          ("sixty", 60))
    )


_CwmStatBucketInterval_Type.__name__ = "Integer32"
_CwmStatBucketInterval_Object = MibTableColumn
cwmStatBucketInterval = _CwmStatBucketInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 145, 1, 2, 1, 1, 1),
    _CwmStatBucketInterval_Type()
)
cwmStatBucketInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwmStatBucketInterval.setStatus("current")
if mibBuilder.loadTexts:
    cwmStatBucketInterval.setUnits("minutes")
if mibBuilder.loadTexts:
    cwmStatBucketInterval.setDescription("This object contains the bucket interval in minutes used in collecting statistics. This specifies the interval over which the module accumulates a sample. This value also defines the amount of time available to NMS application to upload the statistic file in order to not miss one interval worth of data.")


class _CwmStatCollectionInterval_Type(Integer32):
    """Custom type cwmStatCollectionInterval based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              5)
        )
    )
    namedValues = NamedValues(
        *(("default", 0),
          ("one", 1),
          ("five", 5))
    )


_CwmStatCollectionInterval_Type.__name__ = "Integer32"
_CwmStatCollectionInterval_Object = MibTableColumn
cwmStatCollectionInterval = _CwmStatCollectionInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 145, 1, 2, 1, 1, 2),
    _CwmStatCollectionInterval_Type()
)
cwmStatCollectionInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwmStatCollectionInterval.setStatus("current")
if mibBuilder.loadTexts:
    cwmStatCollectionInterval.setUnits("minutes")
if mibBuilder.loadTexts:
    cwmStatCollectionInterval.setDescription("The collection interval of statistics. Within a sampling interval, as defined by cwmStatBucketInterval, statistics counters are updated every collection interval. Default value of collection interval is same as bucket interval. In case of bucket interval being 5 minutes, default(0) and five(5) values for this object has the same effect.")


class _CwmStatCollectionStatus_Type(Integer32):
    """Custom type cwmStatCollectionStatus based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enable", 1),
          ("disable", 2))
    )


_CwmStatCollectionStatus_Type.__name__ = "Integer32"
_CwmStatCollectionStatus_Object = MibTableColumn
cwmStatCollectionStatus = _CwmStatCollectionStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 145, 1, 2, 1, 1, 3),
    _CwmStatCollectionStatus_Type()
)
cwmStatCollectionStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwmStatCollectionStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwmStatCollectionStatus.setDescription("Enables or disables statistics collection on the module.")
_CwmStatCurrentLevel_Type = StatisticsLevel
_CwmStatCurrentLevel_Object = MibTableColumn
cwmStatCurrentLevel = _CwmStatCurrentLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 145, 1, 2, 1, 1, 4),
    _CwmStatCurrentLevel_Type()
)
cwmStatCurrentLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwmStatCurrentLevel.setStatus("current")
if mibBuilder.loadTexts:
    cwmStatCurrentLevel.setDescription("The current statistics level of the module. A change in the card statistic level can take place only after a module reset. This object shows the current module statistic level. While cwmStatLevelConfigured object is used to configure module statistic level. The value set in cwmStatLevelConfigured object will take effect after next module reset.")


class _CwmStatLevelConfigured_Type(StatisticsLevel):
    """Custom type cwmStatLevelConfigured based on StatisticsLevel"""
    defaultValue = 1


_CwmStatLevelConfigured_Type.__name__ = "StatisticsLevel"
_CwmStatLevelConfigured_Object = MibTableColumn
cwmStatLevelConfigured = _CwmStatLevelConfigured_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 145, 1, 2, 1, 1, 5),
    _CwmStatLevelConfigured_Type()
)
cwmStatLevelConfigured.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwmStatLevelConfigured.setStatus("current")
if mibBuilder.loadTexts:
    cwmStatLevelConfigured.setDescription("This object is used to configure the statistics level for the module. The statistics level value set in this object will take effect only on reset of the module. This object can be set only if cwmStatCollectionStatus is set to enable(1). This object cannot be set to notApplicable(0).")
_CwmStatMaximumConnections_Type = Unsigned32
_CwmStatMaximumConnections_Object = MibTableColumn
cwmStatMaximumConnections = _CwmStatMaximumConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 145, 1, 2, 1, 1, 6),
    _CwmStatMaximumConnections_Type()
)
cwmStatMaximumConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwmStatMaximumConnections.setStatus("current")
if mibBuilder.loadTexts:
    cwmStatMaximumConnections.setDescription("The maximum number of connections for which the statistics are being collected.")
_CiscoWanModuleMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
ciscoWanModuleMIBNotificationPrefix = _CiscoWanModuleMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 145, 2)
)
_CiscoWanModuleMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoWanModuleMIBNotifications = _CiscoWanModuleMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 145, 2, 0)
)
_CiscoWanModuleMIBConformance_ObjectIdentity = ObjectIdentity
ciscoWanModuleMIBConformance = _CiscoWanModuleMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 145, 3)
)
_CiscoWanModuleMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoWanModuleMIBCompliances = _CiscoWanModuleMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 145, 3, 1)
)
_CiscoWanModuleMIBGroups_ObjectIdentity = ObjectIdentity
ciscoWanModuleMIBGroups = _CiscoWanModuleMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 145, 3, 2)
)

# Managed Objects groups

cwmConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 145, 3, 2, 1)
)
cwmConfigGroup.setObjects(
      *(("CISCO-WAN-MODULE-MIB", "cwmIngressSCTFileId"),
        ("CISCO-WAN-MODULE-MIB", "cwmIngressSCTFileName"),
        ("CISCO-WAN-MODULE-MIB", "cwmAutoLineDiagEnable"))
)
if mibBuilder.loadTexts:
    cwmConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwmConfigGroup.setDescription("Group containing Module Specific Parameters.")

cwmStatConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 145, 3, 2, 2)
)
cwmStatConfigGroup.setObjects(
      *(("CISCO-WAN-MODULE-MIB", "cwmStatBucketInterval"),
        ("CISCO-WAN-MODULE-MIB", "cwmStatCurrentLevel"),
        ("CISCO-WAN-MODULE-MIB", "cwmStatLevelConfigured"),
        ("CISCO-WAN-MODULE-MIB", "cwmStatCollectionStatus"),
        ("CISCO-WAN-MODULE-MIB", "cwmStatCollectionInterval"),
        ("CISCO-WAN-MODULE-MIB", "cwmStatMaximumConnections"))
)
if mibBuilder.loadTexts:
    cwmStatConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwmStatConfigGroup.setDescription("Group containing statistics configuration.")

cwmConfigGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 145, 3, 2, 3)
)
cwmConfigGroup2.setObjects(
      *(("CISCO-WAN-MODULE-MIB", "cwmSCTFileVerCfg"),
        ("CISCO-WAN-MODULE-MIB", "cwmSCTFileVerOpr"))
)
if mibBuilder.loadTexts:
    cwmConfigGroup2.setStatus("current")
if mibBuilder.loadTexts:
    cwmConfigGroup2.setDescription("Group containing additional Module Specific Parameters.")

cwmUploadGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 145, 3, 2, 4)
)
cwmUploadGroup.setObjects(
    ("CISCO-WAN-MODULE-MIB", "cwmUploadCounter")
)
if mibBuilder.loadTexts:
    cwmUploadGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwmUploadGroup.setDescription("Group containing objects related to configuration changes in a card.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoWanModuleMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 145, 3, 1, 1)
)
ciscoWanModuleMIBCompliance.setObjects(
    ("CISCO-WAN-MODULE-MIB", "cwmConfigGroup")
)
if mibBuilder.loadTexts:
    ciscoWanModuleMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoWanModuleMIBCompliance.setDescription("The Compliance statement for cwmConfigGroup group.")

ciscoWanModuleMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 145, 3, 1, 2)
)
ciscoWanModuleMIBComplianceRev1.setObjects(
      *(("CISCO-WAN-MODULE-MIB", "cwmConfigGroup"),
        ("CISCO-WAN-MODULE-MIB", "cwmConfigGroup2"))
)
if mibBuilder.loadTexts:
    ciscoWanModuleMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoWanModuleMIBComplianceRev1.setDescription("The Compliance statement for cwmConfigGroup group, with addition of SCT file versioning ")

ciscoWanModuleMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 145, 3, 1, 3)
)
ciscoWanModuleMIBComplianceRev2.setObjects(
      *(("CISCO-WAN-MODULE-MIB", "cwmConfigGroup"),
        ("CISCO-WAN-MODULE-MIB", "cwmConfigGroup2"),
        ("CISCO-WAN-MODULE-MIB", "cwmUploadGroup"),
        ("CISCO-WAN-MODULE-MIB", "cwmStatConfigGroup"))
)
if mibBuilder.loadTexts:
    ciscoWanModuleMIBComplianceRev2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoWanModuleMIBComplianceRev2.setDescription("The Compliance statement for cwmConfigGroup group, with addition of SCT file versioning ")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-MODULE-MIB",
    **{"StatisticsLevel": StatisticsLevel,
       "ciscoWanModuleMIB": ciscoWanModuleMIB,
       "cwmMIBObjects": cwmMIBObjects,
       "cwmConfig": cwmConfig,
       "cwmConfigTable": cwmConfigTable,
       "cwmConfigEntry": cwmConfigEntry,
       "cwmIndex": cwmIndex,
       "cwmIngressSCTFileId": cwmIngressSCTFileId,
       "cwmIngressSCTFileName": cwmIngressSCTFileName,
       "cwmAutoLineDiagEnable": cwmAutoLineDiagEnable,
       "cwmSCTFileVerCfg": cwmSCTFileVerCfg,
       "cwmSCTFileVerOpr": cwmSCTFileVerOpr,
       "cwmUploadCounter": cwmUploadCounter,
       "cwmStatsConfig": cwmStatsConfig,
       "cwmStatConfigTable": cwmStatConfigTable,
       "cwmStatConfigEntry": cwmStatConfigEntry,
       "cwmStatBucketInterval": cwmStatBucketInterval,
       "cwmStatCollectionInterval": cwmStatCollectionInterval,
       "cwmStatCollectionStatus": cwmStatCollectionStatus,
       "cwmStatCurrentLevel": cwmStatCurrentLevel,
       "cwmStatLevelConfigured": cwmStatLevelConfigured,
       "cwmStatMaximumConnections": cwmStatMaximumConnections,
       "ciscoWanModuleMIBNotificationPrefix": ciscoWanModuleMIBNotificationPrefix,
       "ciscoWanModuleMIBNotifications": ciscoWanModuleMIBNotifications,
       "ciscoWanModuleMIBConformance": ciscoWanModuleMIBConformance,
       "ciscoWanModuleMIBCompliances": ciscoWanModuleMIBCompliances,
       "ciscoWanModuleMIBCompliance": ciscoWanModuleMIBCompliance,
       "ciscoWanModuleMIBComplianceRev1": ciscoWanModuleMIBComplianceRev1,
       "ciscoWanModuleMIBComplianceRev2": ciscoWanModuleMIBComplianceRev2,
       "ciscoWanModuleMIBGroups": ciscoWanModuleMIBGroups,
       "cwmConfigGroup": cwmConfigGroup,
       "cwmStatConfigGroup": cwmStatConfigGroup,
       "cwmConfigGroup2": cwmConfigGroup2,
       "cwmUploadGroup": cwmUploadGroup}
)
