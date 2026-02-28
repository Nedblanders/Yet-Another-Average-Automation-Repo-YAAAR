# SNMP MIB module (CISCO-IP-PROTOCOL-FILTER-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IP-PROTOCOL-FILTER-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:37:02 2026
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

(CfgFilterGroupName,) = mibBuilder.importSymbols(
    "CISCO-FILTER-GROUP-MIB",
    "CfgFilterGroupName")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(SyslogSeverity,) = mibBuilder.importSymbols(
    "CISCO-SYSLOG-MIB",
    "SyslogSeverity")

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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoIpProtocolMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 278)
)
if mibBuilder.loadTexts:
    ciscoIpProtocolMIB.setRevisions(
        ("2005-04-20 00:00",
         "2003-06-16 00:00",
         "2002-07-11 00:00")
    )
if mibBuilder.loadTexts:
    ciscoIpProtocolMIB.setLastUpdated("200504200000Z")
if mibBuilder.loadTexts:
    ciscoIpProtocolMIB.setOrganization("Cisco System Inc.")
if mibBuilder.loadTexts:
    ciscoIpProtocolMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive, San Jose CA 95134-1706. USA Tel: +1 800 553-NETS E-mail: cs-dot11@cisco.com")
if mibBuilder.loadTexts:
    ciscoIpProtocolMIB.setDescription("The MIB module is for management of information to support packet filtering on IP protocols. The cippfIpProfileTable allows users to create delete, and get information about filter profiles. Filter profiles are uniquely identified by the profile names. Filter profiles can either be of Simple or Extended usage types, and the usage type cannot be changed once it has been created. The cippfIfIpProfileTable applies the filtering profiles to device interfaces running IP. A filter profile can be applied to multiple interfaces. The cippfIpFilterTable contains ordered lists of IP filters for all the filtering profiles. Filters and profiles are related if they are of the same filter profile name. Filters can only be created if their associated filter profiles already exist in the cippfIpProfileTable. Filters of the same profile name belongs to a common profile. The cippfIfIpProfileTable can be configured with information independent from the other. However, if the name of a profile in the cippfIfIpProfileTable matches that of any profile in the cippfIpProfileTable and the profile name of any filter entry in the cippfIpFilterTable, the profile is 'active' and the filter entry is being applied to IP traffic passing through the attached device interfaces. Therefore, any change to the filters in the cippfIpFilterTable or the profile itself in the cippfIpProfileTable will affect all the attached interfaces.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CippfIpFilterProfileName(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )

    if mibBuilder.loadTexts:
        description = "Objects defined with this textual convention are used to identify IP protocol filter profiles. The object value shall be an alphanumeric string."


# MIB Managed Objects in the order of their OIDs

_CiscoIpProtocolFilterMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoIpProtocolFilterMIBNotifs = _CiscoIpProtocolFilterMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 0)
)
_CiscoIpProtocolFilterMIBObjects_ObjectIdentity = ObjectIdentity
ciscoIpProtocolFilterMIBObjects = _CiscoIpProtocolFilterMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1)
)
_CippfIpFilterConfig_ObjectIdentity = ObjectIdentity
cippfIpFilterConfig = _CippfIpFilterConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1)
)
_CippfIpProfileTable_Object = MibTable
cippfIpProfileTable = _CippfIpProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cippfIpProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpProfileTable.setDescription("This table lists all the existing IP protocol filter profiles. These filter profiles contain protocol filters used to filter IP traffic through the device interfaces. The IP protocol filters associated with these profiles are defined in the cippfIpFilterTable. For profiles to be associated with filters, the object value of the cippfIpProfileName of a profile must matches that of the cippfIpProfileName of a filter entry in the cippfIpFilterTable. Filters of the same profile name belong to a common filter profile and are of the same usage type of the profile. This table can only be used to create or delete filter profiles. Deleting any profile in this table will also delete all the associated filters in the cippfIpFilterTable and cause the state of the associated 'active' filter profile in the cippfIfIpProfileTable to be changed to 'notReady'. All of these deleted or changed entries are associated by virtue of the same profile name.")
_CippfIpProfileEntry_Object = MibTableRow
cippfIpProfileEntry = _CippfIpProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 1, 1)
)
cippfIpProfileEntry.setIndexNames(
    (0, "CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpProfileName"),
)
if mibBuilder.loadTexts:
    cippfIpProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpProfileEntry.setDescription("Each entry defines the type, state, and the last object index assigned to a filter of the filter profile.")
_CippfIpProfileName_Type = CippfIpFilterProfileName
_CippfIpProfileName_Object = MibTableColumn
cippfIpProfileName = _CippfIpProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 1, 1, 1),
    _CippfIpProfileName_Type()
)
cippfIpProfileName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cippfIpProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpProfileName.setDescription("This is the unique IP protocol filter profile identifier. If this value is the same as the cippfIpProfileName in the cippfIpFilterTable and the cippfIfIpProfileName in cippfIfIpFilterTable, they are all referring to the same filter profile.")


class _CippfIpProfileType_Type(Integer32):
    """Custom type cippfIpProfileType based on Integer32"""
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
        *(("simple", 1),
          ("extended", 2),
          ("extendedIPv6", 3))
    )


_CippfIpProfileType_Type.__name__ = "Integer32"
_CippfIpProfileType_Object = MibTableColumn
cippfIpProfileType = _CippfIpProfileType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 1, 1, 2),
    _CippfIpProfileType_Type()
)
cippfIpProfileType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cippfIpProfileType.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpProfileType.setDescription("This object determines the usage type this filter profile. This usage type cannot be changed after the profile has been created. The usage type simple(1) implies that the valid objects of each filter entry in the profile in the cippfIpFilterTable only include: cippfIpFilterIndex, cippfIpFilterOrderPosition, cippfIpFilterAction, cippfIpFilterAddressType, cippfIpFilterSrcAddress, cippfIpFilterSrcMask, cippfIpFilterLogEnabled, cippfIpFilterStatus. This means that only the above objects will be used to create the protocol filter, and all other objects will be ignored during filter creation. The usage extended(2) implies that all objects defined in the cippfIpFilterTable are valid for any filter entry in the corresponding profile. The usage extendedIPv6(3) implies that this is a IPv6 profile and all objects defined in the cippfIpFilterTable are valid for any filter entry in the corresponding profile.")


class _CippfIpProfileLastFilterIndex_Type(Unsigned32):
    """Custom type cippfIpProfileLastFilterIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CippfIpProfileLastFilterIndex_Type.__name__ = "Unsigned32"
_CippfIpProfileLastFilterIndex_Object = MibTableColumn
cippfIpProfileLastFilterIndex = _CippfIpProfileLastFilterIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 1, 1, 3),
    _CippfIpProfileLastFilterIndex_Type()
)
cippfIpProfileLastFilterIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cippfIpProfileLastFilterIndex.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpProfileLastFilterIndex.setDescription("This value is the same as the last cippfIpFilterIndex value assigned to a filter of this profile.")
_CippfIpProfileStatus_Type = RowStatus
_CippfIpProfileStatus_Object = MibTableColumn
cippfIpProfileStatus = _CippfIpProfileStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 1, 1, 4),
    _CippfIpProfileStatus_Type()
)
cippfIpProfileStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cippfIpProfileStatus.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpProfileStatus.setDescription("This object controls and reflects the status of rows in this table. To create a filter profile of a particular usage type, the NMS must do a multivarbind set containing both cippfIpProfileStatus and cippfIpProfileType. Creation of rows must be done via 'createAndGo' for all profiles. When the agent successfully creates the filter profile, this object is set to 'active' by the agent. To delete a row, set this object value to 'destroy'.")
_CippfIfIpProfileTable_Object = MibTable
cippfIfIpProfileTable = _CippfIfIpProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cippfIfIpProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cippfIfIpProfileTable.setDescription("This table lists all the IP protocol filter profiles being applied to IP traffic on the device interfaces. An IP protocol filter profile can be shared by multiple interfaces. The filter profiles are defined in the cippfIpProfileTable, and filters of these profiles are defined in the cippfIpFilterTable. Protocol filter profiles and their associated filters can be 'attached to' or 'removed from' in-bound or out-bound interfaces. Both existing and non-existing protocol filter profiles can be 'attached to' the interfaces. However, the cippfIfIpProfileStatus will only become 'active' if the filter profile exists in the cippfIpProfileTable, and the filters will then be applied to the IP traffic through the interface. Modification of any filters associated with a shared profile will affect all interfaces sharing that profile. Each interface can only be attached with one protocol filter profile on the in-bound direction and one on the out-bound direction.")
_CippfIfIpProfileEntry_Object = MibTableRow
cippfIfIpProfileEntry = _CippfIfIpProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 2, 1)
)
cippfIfIpProfileEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIfIpProfileDirection"),
)
if mibBuilder.loadTexts:
    cippfIfIpProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cippfIfIpProfileEntry.setDescription("Each entry attaches an IP traffic filter profile to a particular device interface and a specific traffic direction. The interface can be of any ifType supporting and running IP.")


class _CippfIfIpProfileDirection_Type(Integer32):
    """Custom type cippfIfIpProfileDirection based on Integer32"""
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
        *(("inbound", 1),
          ("outbound", 2),
          ("inboundIPv6", 3),
          ("outboundIPv6", 4))
    )


_CippfIfIpProfileDirection_Type.__name__ = "Integer32"
_CippfIfIpProfileDirection_Object = MibTableColumn
cippfIfIpProfileDirection = _CippfIfIpProfileDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 2, 1, 1),
    _CippfIfIpProfileDirection_Type()
)
cippfIfIpProfileDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cippfIfIpProfileDirection.setStatus("current")
if mibBuilder.loadTexts:
    cippfIfIpProfileDirection.setDescription("This object determines whether this filter profile is applied to inbound or outbound traffic of a particular interface. The possible value(s) are: inbound - inbound traffic. outbound - outbound traffic. inboundIPv6 - IPv6 inbound traffic. outboundIPv6 - IPv6 outbound traffic.")
_CippfIfIpProfileName_Type = CippfIpFilterProfileName
_CippfIfIpProfileName_Object = MibTableColumn
cippfIfIpProfileName = _CippfIfIpProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 2, 1, 2),
    _CippfIfIpProfileName_Type()
)
cippfIfIpProfileName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cippfIfIpProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cippfIfIpProfileName.setDescription("This is the unique IP protocol filter profile identifier. This value must be the same as one of the existing cippfIpProfileName object values in the cippfIpProfileTable for this profile and the cippfIfIpProfileStatus of value 'createAndGo' to become 'active'. If this object value does not match any existing cippfIpProfileName, an entry of this table can only be created with cippfIfIpProfileStatus in 'createAndWait' state. The entry can only be made 'active' by the agent when the corresponding cippfIpProfileName is added to the cippfIpProfileTable.")
_CippfIfIpProfileStatus_Type = RowStatus
_CippfIfIpProfileStatus_Object = MibTableColumn
cippfIfIpProfileStatus = _CippfIfIpProfileStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 2, 1, 3),
    _CippfIfIpProfileStatus_Type()
)
cippfIfIpProfileStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cippfIfIpProfileStatus.setStatus("current")
if mibBuilder.loadTexts:
    cippfIfIpProfileStatus.setDescription("This object controls and reflects the status of rows in this table. To apply this filter profile or remove this filter profile, the NMS must do a multivarbind set containing both cippfIfIpProfileStatus and cippfIfIpProfileName. Creation of rows may be done via 'createAndGo' for profiles already exist in the cippfIpProfileTable, and the filter profile will only be effective when this object is set to 'active' by the agent. Creation of rows may also be done via 'createAndWait' for profiles do not exist in the cippfIpProfileTable. This object will be set by the agent to 'notReady', and the filter profile will not participate in IP filtering. This object will only be set to 'active' when there is a corresponding 'active' profile in the cippfIpProfileTable. To remove a row, set this object value to 'destroy'.")
_CippfIpFilterTable_Object = MibTable
cippfIpFilterTable = _CippfIpFilterTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cippfIpFilterTable.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterTable.setDescription("This table contains ordered lists of filters for all the IP protocol filter profiles. Device traffic filtering system applies filters of a filter profile according to the filter order position. IP packets matching any filter will be processed according to the matching action specified by the filter or they will be discarded if they do not match any filters. Any IP packet through an interface can theoretically match multiple filters or rows of this table of the same filter profile. When applying a filter to a packet, the cippfIfIpProfileTable is used to first identify the filter profile to use, then this table is scanned according to filter profile name and filter order position. If the packet matches all criteria for that row, the action defined in the cippfIpFilterAction object of the row will be taken. If the action for the matching filter is deny(1), the packet is discarded and the processing is completed. If the action for the matching filter is permit(2), the packet is accepted and permitted to be processed by the bridging or routing logic. If the packet matches no filter in this table, the packet is always deny(1) and will be dropped. To create a filter, the cippfIpProfileName must already exists in the cippfIpProfileTable. No filter can be created without an existing filter in the cippfIpProfileTable. If the filter profile is deleted from the cippfIpProfileTable, all the associated filters in this table will also be deleted.")
_CippfIpFilterEntry_Object = MibTableRow
cippfIpFilterEntry = _CippfIpFilterEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 3, 1)
)
cippfIpFilterEntry.setIndexNames(
    (0, "CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpProfileName"),
    (0, "CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpFilterIndex"),
)
if mibBuilder.loadTexts:
    cippfIpFilterEntry.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterEntry.setDescription("Each entry is an IP Protocol traffic filter within an IP filter profile. Entries with the same cippfIpProfileName belong to the same IP filter profile.")


class _CippfIpFilterIndex_Type(Unsigned32):
    """Custom type cippfIpFilterIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CippfIpFilterIndex_Type.__name__ = "Unsigned32"
_CippfIpFilterIndex_Object = MibTableColumn
cippfIpFilterIndex = _CippfIpFilterIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 3, 1, 1),
    _CippfIpFilterIndex_Type()
)
cippfIpFilterIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cippfIpFilterIndex.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterIndex.setDescription("This index uniquely identifies the IP protocol filters within this table and among all filter profiles. When a new filter is added and if this value is '0', the filter will be appended as the last entry for the corresponding profile in this table. For any set operation, the cippfIpFilterIndex value must match the index of an existing 'active' filter for the set operation to be successful.")


class _CippfIpFilterOrderPosition_Type(Unsigned32):
    """Custom type cippfIpFilterOrderPosition based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CippfIpFilterOrderPosition_Type.__name__ = "Unsigned32"
_CippfIpFilterOrderPosition_Object = MibTableColumn
cippfIpFilterOrderPosition = _CippfIpFilterOrderPosition_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 3, 1, 2),
    _CippfIpFilterOrderPosition_Type()
)
cippfIpFilterOrderPosition.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cippfIpFilterOrderPosition.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterOrderPosition.setDescription("This object is used to order the IP protocol filters within a filter profile. The filter with the lowest order position number is applied first, that is cippfIpFilterOrderPosition '1'. The order position number among all filters of a profile is always consecutive. The agent will automatically arrange the order position to a consecutive manner for the filter entries within the profile after each addition (when the created entry moves to 'active' state) and modification or deletion (when the active entry moves out from 'active' state) of any filter. For example, a new filter is added to an empty profile with the cippfIpFilterOrderPosition '2' , the filter will be actually positioned to cippfIpFilterOrderPosition '1' by the agent. Moreover, if there are 3 filters in the profile and their order positions are 1, 2, and 3. Adding a new filter with any cippfIpFilterOrderPosition greater than '3' will produce the same effect. The new filter will actually be in position '4' because the agent maintains the filters in consecutive order. When a filter is removed from a profile, the filters following this filter will be moved forward and decrement their order position numbers. For example, if there are 6 filters in the profile and their order positions are 1, 2, 3, 4, 5, 6. Deleting the filter of cippfIpFilterOrderPosition '4' will cause the existing filters of cippfIpFilterOrderPosition '5' and '6' to change to '4' and '5' respectively. When a filter is added to the order position of an existing filter of the same profile, the existing filter entry and all subsequent entries following it will increment their cippfIpFilterOrderPosition. This essentially move the existing filters towards the end of the filter profile. For example, if there are 6 filters in the profile, and their cippfIpFilterOrderPosition values are 1, 2, 3, 4, 5, 6. If the user would like to add a new one and specifies '4' to be the cippfIpFilterOrderPosition of the new filter, the existing filters of cippfIpFilterOrderPosition values 4, 5, 6 will become 5, 6, 7. The cippfIpFilterOrderPosition value '0' is a special number meaning to append the filter to the last filter of the profile. Continue with our previous example, if another new filter is added and the user specifies the cippfIpFilterOrderPosition to be '0'. The new filter will actually be created with cippfIpFilterOrderPosition equal to 8. Finally, moving a filter within a profile will have the same effect of first deleting and then adding the filter to the new position. For example, if the filter of cippfIpFilterOrderPosition 2 is moved to 4, the filters originally at the cippfIpFilterOrderPosition 3 and 4 will be moved forward to 2 and 3 respectively and filters of all other cippfIpFilterOrderPosition values will remain unchanged.")


class _CippfIpFilterAction_Type(Integer32):
    """Custom type cippfIpFilterAction based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("deny", 1),
          ("permit", 2))
    )


_CippfIpFilterAction_Type.__name__ = "Integer32"
_CippfIpFilterAction_Object = MibTableColumn
cippfIpFilterAction = _CippfIpFilterAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 3, 1, 3),
    _CippfIpFilterAction_Type()
)
cippfIpFilterAction.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cippfIpFilterAction.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterAction.setDescription("If it is set to deny(1), all packets matching this filter will be discarded and scanning of the remainder of the filter list will be aborted. If it is set to permit(2), all packets matching this filter will be allowed for further bridging or routing processing.")
_CippfIpFilterAddressType_Type = InetAddressType
_CippfIpFilterAddressType_Object = MibTableColumn
cippfIpFilterAddressType = _CippfIpFilterAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 3, 1, 4),
    _CippfIpFilterAddressType_Type()
)
cippfIpFilterAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cippfIpFilterAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterAddressType.setDescription("This is the IP address type of for the cippfIpFilterSrcAddress, cippfIpFilterSrcMask, cippfIpFilterDestAddress, and cippfIpFilterDestMask.")


class _CippfIpFilterSrcAddress_Type(InetAddress):
    """Custom type cippfIpFilterSrcAddress based on InetAddress"""
    defaultValue = OctetString("0")


_CippfIpFilterSrcAddress_Type.__name__ = "InetAddress"
_CippfIpFilterSrcAddress_Object = MibTableColumn
cippfIpFilterSrcAddress = _CippfIpFilterSrcAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 3, 1, 5),
    _CippfIpFilterSrcAddress_Type()
)
cippfIpFilterSrcAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cippfIpFilterSrcAddress.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterSrcAddress.setDescription("The source IP address to be matched for this filter. A value of zero causes all source address to match. The object value has to be consistent with the type specified in cippfIpFilterAddressType.")


class _CippfIpFilterSrcMask_Type(InetAddress):
    """Custom type cippfIpFilterSrcMask based on InetAddress"""
    defaultHexValue = "ffffffff"


_CippfIpFilterSrcMask_Type.__name__ = "InetAddress"
_CippfIpFilterSrcMask_Object = MibTableColumn
cippfIpFilterSrcMask = _CippfIpFilterSrcMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 3, 1, 6),
    _CippfIpFilterSrcMask_Type()
)
cippfIpFilterSrcMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cippfIpFilterSrcMask.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterSrcMask.setDescription("This is the wildcard mask for the cippfIpFilterSrcAddress bits that must match. 0 bits in the mask indicate the corresponding bits in the cippfIpFilterSrcAddress must match in order for the matching to be successful, and 1 bits are don't care bits in the matching. A value of zero causes only IP packets of source address the same as cippfIpFilterSrcAddress to match. This object value has to be consistent with the type specified in cippfIpFilterAddressType.")


class _CippfIpFilterDestAddress_Type(InetAddress):
    """Custom type cippfIpFilterDestAddress based on InetAddress"""
    defaultValue = OctetString("0")


_CippfIpFilterDestAddress_Type.__name__ = "InetAddress"
_CippfIpFilterDestAddress_Object = MibTableColumn
cippfIpFilterDestAddress = _CippfIpFilterDestAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 3, 1, 7),
    _CippfIpFilterDestAddress_Type()
)
cippfIpFilterDestAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cippfIpFilterDestAddress.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterDestAddress.setDescription("The destination IP address to be matched for this filter. A value of zero causes all source address to match. The object value has to be consistent with the type specified in cippfIpFilterAddressType.")


class _CippfIpFilterDestMask_Type(InetAddress):
    """Custom type cippfIpFilterDestMask based on InetAddress"""
    defaultHexValue = "ffffffff"


_CippfIpFilterDestMask_Type.__name__ = "InetAddress"
_CippfIpFilterDestMask_Object = MibTableColumn
cippfIpFilterDestMask = _CippfIpFilterDestMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 3, 1, 8),
    _CippfIpFilterDestMask_Type()
)
cippfIpFilterDestMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cippfIpFilterDestMask.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterDestMask.setDescription("This is the wildcard mask for the cippfIpFilterDestAddress bits that must match. 0 bits in the mask indicate the corresponding bits in the cippfIpFilterDestAddress must match in order for the matching to be successful, and 1 bits are don't care bits in the matching. A value of zero causes only IP packets of source address the same as cippfIpFilterSrcAddress to match. This object value has to be consistent with the type specified in cippfIpFilterAddressType.")


class _CippfIpFilterProtocol_Type(Integer32):
    """Custom type cippfIpFilterProtocol based on Integer32"""
    defaultValue = -1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 255),
    )


_CippfIpFilterProtocol_Type.__name__ = "Integer32"
_CippfIpFilterProtocol_Object = MibTableColumn
cippfIpFilterProtocol = _CippfIpFilterProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 3, 1, 9),
    _CippfIpFilterProtocol_Type()
)
cippfIpFilterProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cippfIpFilterProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterProtocol.setReference("RFC-790, ASSIGNED NUMBERS, September 1981, Section ASSIGNED INTERNET PROTOCOL NUMBERS.")
if mibBuilder.loadTexts:
    cippfIpFilterProtocol.setDescription("This filter protocol object matches the Internet Protocol Number in the packets. These IP numbers are defined in the Network Working Group Request for Comments (RFC) documents. For example, Cisco commonly used protocol includes: 1 - Internet Control Message Protocol 2 - Internet Gateway Message Protocol 4 - IP in IP tunneling 6 - Transmission Control Protocol 9 - Cisco's IGRP routing protocol 17 - User Datagram Protocol 47 - Cisco's GRE tunneling 50 - Encapsulation Security Payload 51 - Authentication Header Protocol 88 - Cisco's EIGRP routing protocol 89 - OSPF routing protocol 94 - KA9Q NOS compatible IP over IP tunneling 103 - Protocol Independent Multicast 108 - Payload Compression Protocol Setting this object to '-1' will make the filtering match any IP number.")


class _CippfIpFilterSrcPortLow_Type(InetPortNumber):
    """Custom type cippfIpFilterSrcPortLow based on InetPortNumber"""
    defaultValue = 0


_CippfIpFilterSrcPortLow_Type.__name__ = "InetPortNumber"
_CippfIpFilterSrcPortLow_Object = MibTableColumn
cippfIpFilterSrcPortLow = _CippfIpFilterSrcPortLow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 3, 1, 10),
    _CippfIpFilterSrcPortLow_Type()
)
cippfIpFilterSrcPortLow.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cippfIpFilterSrcPortLow.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterSrcPortLow.setDescription("If cippfIpFilterProtocol is udp or tcp, this is the inclusive lower bound of the transport-layer source port range that is to be matched, otherwise it is ignored during matching. This value must be equal to or less than the value specified for this entry in cippfIpFilterSrcPortHigh.")


class _CippfIpFilterSrcPortHigh_Type(InetPortNumber):
    """Custom type cippfIpFilterSrcPortHigh based on InetPortNumber"""
    defaultValue = 65535


_CippfIpFilterSrcPortHigh_Type.__name__ = "InetPortNumber"
_CippfIpFilterSrcPortHigh_Object = MibTableColumn
cippfIpFilterSrcPortHigh = _CippfIpFilterSrcPortHigh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 3, 1, 11),
    _CippfIpFilterSrcPortHigh_Type()
)
cippfIpFilterSrcPortHigh.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cippfIpFilterSrcPortHigh.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterSrcPortHigh.setDescription("If cippfIpFilterProtocol is udp or tcp, this is the inclusive upper bound of the transport-layer source port range that is to be matched, otherwise it is ignored during matching. This value must be equal to or greater than the value specified for this entry in cippfIpFilterSrcPortLow. If this value is '0', the udp or tcp port number is ignored during matching.")


class _CippfIpFilterDestPortLow_Type(InetPortNumber):
    """Custom type cippfIpFilterDestPortLow based on InetPortNumber"""
    defaultValue = 0


_CippfIpFilterDestPortLow_Type.__name__ = "InetPortNumber"
_CippfIpFilterDestPortLow_Object = MibTableColumn
cippfIpFilterDestPortLow = _CippfIpFilterDestPortLow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 3, 1, 12),
    _CippfIpFilterDestPortLow_Type()
)
cippfIpFilterDestPortLow.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cippfIpFilterDestPortLow.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterDestPortLow.setDescription("If cippfIpFilterProtocol is udp or tcp, this is the inclusive lower bound of the transport-layer destination port range that is to be matched, otherwise it is ignored during matching. This value must be equal to or less than the value specified for this entry in cippfIpFilterDestPortHigh.")


class _CippfIpFilterDestPortHigh_Type(InetPortNumber):
    """Custom type cippfIpFilterDestPortHigh based on InetPortNumber"""
    defaultValue = 65535


_CippfIpFilterDestPortHigh_Type.__name__ = "InetPortNumber"
_CippfIpFilterDestPortHigh_Object = MibTableColumn
cippfIpFilterDestPortHigh = _CippfIpFilterDestPortHigh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 3, 1, 13),
    _CippfIpFilterDestPortHigh_Type()
)
cippfIpFilterDestPortHigh.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cippfIpFilterDestPortHigh.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterDestPortHigh.setDescription("If cippfIpFilterProtocol is udp or tcp, this is the inclusive upper bound of the transport-layer destination port range that is to be matched, otherwise it is ignored during matching. This value must be equal to or greater than the value specified for this entry in cippfIpFilterDestPortLow. If this value is '0', the udp or tcp port number is ignored during matching.")


class _CippfIpFilterPrecedence_Type(Integer32):
    """Custom type cippfIpFilterPrecedence based on Integer32"""
    defaultValue = -1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(-1,
              0,
              1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("any", -1),
          ("routine", 0),
          ("priority", 1),
          ("immediate", 2),
          ("flash", 3),
          ("flashOverride", 4),
          ("critical", 5),
          ("internet", 6),
          ("network", 7))
    )


_CippfIpFilterPrecedence_Type.__name__ = "Integer32"
_CippfIpFilterPrecedence_Object = MibTableColumn
cippfIpFilterPrecedence = _CippfIpFilterPrecedence_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 3, 1, 14),
    _CippfIpFilterPrecedence_Type()
)
cippfIpFilterPrecedence.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cippfIpFilterPrecedence.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterPrecedence.setReference("RFC-791, INTERNET PROTOCOL DARPA INTERNET PROGRAM PROTOCOL SPECIFICATION, September 1981, Section 3.1, Internet Header Format.")
if mibBuilder.loadTexts:
    cippfIpFilterPrecedence.setDescription("The IP traffic precedence parameters in each packet are used to guide the selection of the actual service parameters when transmitting a datagram through a particular network. Most network treats high precedence traffic as more important than other traffic. The IP Precedence value ranges from '0' to '7', with '7' the highest precedence and '0' the lowest precedence. This object sets criteria for matching the IP packet precedence parameter. The object value '-1' means to match packets of any IP precedence. In other words, the IP precedence parameter will not to checked if this object is '-1'. The precedence level are: routine(0) - Routine traffic precedence priority(1) - Priority traffic precedence immediate(2) - Immediate traffic precedence flash(3) - Flash traffic precedence flashOverride(4) - Flash-override traffic precedence critical(5) - Critical precedence internet(6) - Internetwork control traffic precedence network(7) - Network control traffic precedence.")


class _CippfIpFilterTos_Type(Integer32):
    """Custom type cippfIpFilterTos based on Integer32"""
    defaultValue = -1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 15),
    )


_CippfIpFilterTos_Type.__name__ = "Integer32"
_CippfIpFilterTos_Object = MibTableColumn
cippfIpFilterTos = _CippfIpFilterTos_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 3, 1, 15),
    _CippfIpFilterTos_Type()
)
cippfIpFilterTos.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cippfIpFilterTos.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterTos.setDescription("This is the value to match to the Type of Service (TOS) of the packet. The TOS values ranges from '0' to '15'. The value '-1' matches any TOS value.")


class _CippfIpFilterLogEnabled_Type(TruthValue):
    """Custom type cippfIpFilterLogEnabled based on TruthValue"""
    defaultValue = 2


_CippfIpFilterLogEnabled_Type.__name__ = "TruthValue"
_CippfIpFilterLogEnabled_Object = MibTableColumn
cippfIpFilterLogEnabled = _CippfIpFilterLogEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 3, 1, 16),
    _CippfIpFilterLogEnabled_Type()
)
cippfIpFilterLogEnabled.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cippfIpFilterLogEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterLogEnabled.setDescription("This object specifies whether filtered packets will be logged by the filtering subsystem or not. If it is true(1), then all packets will be logged. If it is false(2), then no packet will be logged.")
_CippfIpFilterStatus_Type = RowStatus
_CippfIpFilterStatus_Object = MibTableColumn
cippfIpFilterStatus = _CippfIpFilterStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 3, 1, 17),
    _CippfIpFilterStatus_Type()
)
cippfIpFilterStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cippfIpFilterStatus.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterStatus.setDescription("This object controls and reflects the status of rows in this table. Creation of rows must be done via 'createAndGo' and this object will become 'active' if the NMS performs a multivarbind set containing this object and the cippfIpFilterOrderPosition. The default matching action of a new filter is deny(1). Any object in a row can be modified any time when the row is in the 'active' state. Removal of a row can be done via setting this object to 'destroy'.")


class _CippfIpFilterICMPType_Type(Integer32):
    """Custom type cippfIpFilterICMPType based on Integer32"""
    defaultValue = -1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 255),
    )


_CippfIpFilterICMPType_Type.__name__ = "Integer32"
_CippfIpFilterICMPType_Object = MibTableColumn
cippfIpFilterICMPType = _CippfIpFilterICMPType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 3, 1, 18),
    _CippfIpFilterICMPType_Type()
)
cippfIpFilterICMPType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cippfIpFilterICMPType.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterICMPType.setReference("RFC-792 INTERNET CONTROL MESSAGE PROTOCOL")
if mibBuilder.loadTexts:
    cippfIpFilterICMPType.setDescription("This filter specifies the ICMP message type to be matched. Setting this object to '-1' will make the filtering match any ICMP message type.")


class _CippfIpFilterTCPEstablished_Type(TruthValue):
    """Custom type cippfIpFilterTCPEstablished based on TruthValue"""
    defaultValue = 2


_CippfIpFilterTCPEstablished_Type.__name__ = "TruthValue"
_CippfIpFilterTCPEstablished_Object = MibTableColumn
cippfIpFilterTCPEstablished = _CippfIpFilterTCPEstablished_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 3, 1, 19),
    _CippfIpFilterTCPEstablished_Type()
)
cippfIpFilterTCPEstablished.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cippfIpFilterTCPEstablished.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterTCPEstablished.setDescription("This filter if 'true' specifies that for TCP protocol, in an established connection, a match occurs if the TCP datagram has the ACK,FIN,PSH,RST,SYN or URG control bits set. If 'false' a match will occur for any TCP datagram. ")


class _CippfIpFilterFragments_Type(TruthValue):
    """Custom type cippfIpFilterFragments based on TruthValue"""
    defaultValue = 2


_CippfIpFilterFragments_Type.__name__ = "TruthValue"
_CippfIpFilterFragments_Object = MibTableColumn
cippfIpFilterFragments = _CippfIpFilterFragments_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 3, 1, 20),
    _CippfIpFilterFragments_Type()
)
cippfIpFilterFragments.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cippfIpFilterFragments.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterFragments.setDescription("If 'true', this filter applies only to the second and further fragments of fragmented packets. If 'false', the filter will only match head fragments or unfragmented packets. Note: Second and subsequent fragments do not contain source or destination ports info, therefore cannot be filtered on that basis.")


class _CippfIpFilterICMPCode_Type(Integer32):
    """Custom type cippfIpFilterICMPCode based on Integer32"""
    defaultValue = -1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 255),
    )


_CippfIpFilterICMPCode_Type.__name__ = "Integer32"
_CippfIpFilterICMPCode_Object = MibTableColumn
cippfIpFilterICMPCode = _CippfIpFilterICMPCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 3, 1, 21),
    _CippfIpFilterICMPCode_Type()
)
cippfIpFilterICMPCode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cippfIpFilterICMPCode.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterICMPCode.setReference("RFC-792 INTERNET CONTROL MESSAGE PROTOCOL")
if mibBuilder.loadTexts:
    cippfIpFilterICMPCode.setDescription("This filter specifies the ICMP message code to be matched. Setting this object to '-1' will make the filtering match any ICMP code.")


class _CippfIpFilterSrcIPGroupName_Type(CfgFilterGroupName):
    """Custom type cippfIpFilterSrcIPGroupName based on CfgFilterGroupName"""
    defaultValue = OctetString("")


_CippfIpFilterSrcIPGroupName_Type.__name__ = "CfgFilterGroupName"
_CippfIpFilterSrcIPGroupName_Object = MibTableColumn
cippfIpFilterSrcIPGroupName = _CippfIpFilterSrcIPGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 3, 1, 22),
    _CippfIpFilterSrcIPGroupName_Type()
)
cippfIpFilterSrcIPGroupName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cippfIpFilterSrcIPGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterSrcIPGroupName.setReference("Refer following tables in CISCO-FILTER-GROUP-MIB: cfgFilterGroupTable cfgFilterNetworkGroupTable.")
if mibBuilder.loadTexts:
    cippfIpFilterSrcIPGroupName.setDescription("This object identifies the filter group containing information about source IP addresses and masks that need to be matched for this filter. This value must match an entry in cfgFilterGroupTable whose cfgFilterGroupType value is set to 'network' and must match an entry in cfgFilterNetworkGroupTable. This object cannot be set if any of the following objects are set: cippfIpFilterSrcAddress cippfIpFilterSrcMask. This object is not instantiated if not applicable.")


class _CippfIpFilterDstIPGroupName_Type(CfgFilterGroupName):
    """Custom type cippfIpFilterDstIPGroupName based on CfgFilterGroupName"""
    defaultValue = OctetString("")


_CippfIpFilterDstIPGroupName_Type.__name__ = "CfgFilterGroupName"
_CippfIpFilterDstIPGroupName_Object = MibTableColumn
cippfIpFilterDstIPGroupName = _CippfIpFilterDstIPGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 3, 1, 23),
    _CippfIpFilterDstIPGroupName_Type()
)
cippfIpFilterDstIPGroupName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cippfIpFilterDstIPGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterDstIPGroupName.setReference("Refer following tables in CISCO-FILTER-GROUP-MIB: cfgFilterGroupTable cfgFilterNetworkGroupTable.")
if mibBuilder.loadTexts:
    cippfIpFilterDstIPGroupName.setDescription("This object identifies the filter group containing information about destination IP addresses and masks that need to be matched for this filter. This value must match an entry in cfgFilterGroupTable whose cfgFilterGroupType value is set to 'network' and must match an entry in cfgFilterNetworkGroupTable. This object cannot be set if any of the following objects are set: cippfIpFilterDestAddress cippfIpFilterDestMask. This object is not instantiated if not applicable.")


class _CippfIpFilterProtocolGroupName_Type(CfgFilterGroupName):
    """Custom type cippfIpFilterProtocolGroupName based on CfgFilterGroupName"""
    defaultValue = OctetString("")


_CippfIpFilterProtocolGroupName_Type.__name__ = "CfgFilterGroupName"
_CippfIpFilterProtocolGroupName_Object = MibTableColumn
cippfIpFilterProtocolGroupName = _CippfIpFilterProtocolGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 3, 1, 24),
    _CippfIpFilterProtocolGroupName_Type()
)
cippfIpFilterProtocolGroupName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cippfIpFilterProtocolGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterProtocolGroupName.setReference("Refer following tables in CISCO-FILTER-GROUP-MIB: cfgFilterGroupTable cfgFilterProtocolGroupTable.")
if mibBuilder.loadTexts:
    cippfIpFilterProtocolGroupName.setDescription("This object identifies the filter group containing information about internet protocol numbers. This value must match an entry in cfgFilterGroupTable whose cfgFilterGroupType value is set to 'service' and must match an entry in cfgFilterServiceGroupTable. This object cannot be set if any of the following objects are set: cippfIpFilterProtocol. This object is not instantiated if not applicable.")


class _CippfIpFilterSrcServiceGroupName_Type(CfgFilterGroupName):
    """Custom type cippfIpFilterSrcServiceGroupName based on CfgFilterGroupName"""
    defaultValue = OctetString("")


_CippfIpFilterSrcServiceGroupName_Type.__name__ = "CfgFilterGroupName"
_CippfIpFilterSrcServiceGroupName_Object = MibTableColumn
cippfIpFilterSrcServiceGroupName = _CippfIpFilterSrcServiceGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 3, 1, 25),
    _CippfIpFilterSrcServiceGroupName_Type()
)
cippfIpFilterSrcServiceGroupName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cippfIpFilterSrcServiceGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterSrcServiceGroupName.setReference("Refer following tables in CISCO-FILTER-GROUP-MIB: cfgFilterGroupTable cfgFilterServiceGroupTable.")
if mibBuilder.loadTexts:
    cippfIpFilterSrcServiceGroupName.setDescription("This object identifies the filter group containing information about port(TCP/UDP) numbers. This value must match an entry in cfgFilterGroupTable whose cfgFilterGroupType value is set to 'service' and must match an entry in cfgFilterServiceGroupTable. This object cannot be set if any of the following objects are set: cippfIpFilterSrcPortLow cippfIpFilterSrcPortHigh This object is not instantiated if not applicable.")


class _CippfIpFilterDstServiceGroupName_Type(CfgFilterGroupName):
    """Custom type cippfIpFilterDstServiceGroupName based on CfgFilterGroupName"""
    defaultValue = OctetString("")


_CippfIpFilterDstServiceGroupName_Type.__name__ = "CfgFilterGroupName"
_CippfIpFilterDstServiceGroupName_Object = MibTableColumn
cippfIpFilterDstServiceGroupName = _CippfIpFilterDstServiceGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 3, 1, 26),
    _CippfIpFilterDstServiceGroupName_Type()
)
cippfIpFilterDstServiceGroupName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cippfIpFilterDstServiceGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterDstServiceGroupName.setReference("Refer following tables in CISCO-FILTER-GROUP-MIB: cfgFilterGroupTable cfgFilterServiceGroupTable.")
if mibBuilder.loadTexts:
    cippfIpFilterDstServiceGroupName.setDescription("This object identifies the filter group containing information about port(TCP/UDP) numbers. This value must match an entry in cfgFilterGroupTable whose cfgFilterGroupType value is set to 'service' and must match an entry in cfgFilterServiceGroupTable. This object cannot be set if any of the following objects are set: cippfIpFilterDestPortLow cippfIpFilterDestPortHigh This object is not instantiated if not applicable.")


class _CippfIpFilterICMPGroupName_Type(CfgFilterGroupName):
    """Custom type cippfIpFilterICMPGroupName based on CfgFilterGroupName"""
    defaultValue = OctetString("")


_CippfIpFilterICMPGroupName_Type.__name__ = "CfgFilterGroupName"
_CippfIpFilterICMPGroupName_Object = MibTableColumn
cippfIpFilterICMPGroupName = _CippfIpFilterICMPGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 3, 1, 27),
    _CippfIpFilterICMPGroupName_Type()
)
cippfIpFilterICMPGroupName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cippfIpFilterICMPGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterICMPGroupName.setReference("Refer following tables in CISCO-FILTER-GROUP-MIB: cfgFilterGroupTable cfgFilterICMPGroupTable.")
if mibBuilder.loadTexts:
    cippfIpFilterICMPGroupName.setDescription("This object identifies the filter group containing information about ICMP message. This value must match an entry in cfgFilterGroupTable whose cfgFilterGroupType value is set to 'icmp' and must match an entry in cfgFilterICMPGroupTable. This object cannot be set if any of the following objects are set: cippfIpFilterICMPType cippfIpFilterICMPCode. This object is not instantiated if not applicable.")
_CippfIpFilterExtTable_Object = MibTable
cippfIpFilterExtTable = _CippfIpFilterExtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 4)
)
if mibBuilder.loadTexts:
    cippfIpFilterExtTable.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterExtTable.setDescription("This table is an extension to cippfIpFilterTable. This table is used for configuring the objects that are used for reporting the information about filters and reporting the logs. These objects do not change the match criteria for the filter but assist in troubleshooting the matched criteria.")
_CippfIpFilterExtEntry_Object = MibTableRow
cippfIpFilterExtEntry = _CippfIpFilterExtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cippfIpFilterExtEntry.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterExtEntry.setDescription("An entry in filter extension table. Each entry contains information on the description of the filter and logging related objects.")


class _CippfIpFilterExtDescription_Type(SnmpAdminString):
    """Custom type cippfIpFilterExtDescription based on SnmpAdminString"""
    defaultValue = OctetString("")


_CippfIpFilterExtDescription_Type.__name__ = "SnmpAdminString"
_CippfIpFilterExtDescription_Object = MibTableColumn
cippfIpFilterExtDescription = _CippfIpFilterExtDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 4, 1, 1),
    _CippfIpFilterExtDescription_Type()
)
cippfIpFilterExtDescription.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cippfIpFilterExtDescription.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterExtDescription.setDescription("This object is used for configuring description of the filter.")


class _CippfIpFilterExtLogLevel_Type(SyslogSeverity):
    """Custom type cippfIpFilterExtLogLevel based on SyslogSeverity"""
    defaultValue = 7


_CippfIpFilterExtLogLevel_Type.__name__ = "SyslogSeverity"
_CippfIpFilterExtLogLevel_Object = MibTableColumn
cippfIpFilterExtLogLevel = _CippfIpFilterExtLogLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 4, 1, 2),
    _CippfIpFilterExtLogLevel_Type()
)
cippfIpFilterExtLogLevel.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cippfIpFilterExtLogLevel.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterExtLogLevel.setDescription("This object is used for specifying the log level (severity) used in syslog for this filter.")


class _CippfIpFilterExtLogInterval_Type(Unsigned32):
    """Custom type cippfIpFilterExtLogInterval based on Unsigned32"""
    defaultValue = 300


_CippfIpFilterExtLogInterval_Type.__name__ = "Unsigned32"
_CippfIpFilterExtLogInterval_Object = MibTableColumn
cippfIpFilterExtLogInterval = _CippfIpFilterExtLogInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 1, 4, 1, 3),
    _CippfIpFilterExtLogInterval_Type()
)
cippfIpFilterExtLogInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cippfIpFilterExtLogInterval.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterExtLogInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cippfIpFilterExtLogInterval.setDescription("This object is used for configuring the time interval at which the syslog message for this filter to be generated.")
_CippfIpFilterStats_ObjectIdentity = ObjectIdentity
cippfIpFilterStats = _CippfIpFilterStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 2)
)
_CippfIpFilterStatsTable_Object = MibTable
cippfIpFilterStatsTable = _CippfIpFilterStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cippfIpFilterStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterStatsTable.setDescription("This table defines a set of statistics related to packet filter. The statistics related to matched filters are available here.")
_CippfIpFilterStatsEntry_Object = MibTableRow
cippfIpFilterStatsEntry = _CippfIpFilterStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 2, 1, 1)
)
cippfIpFilterStatsEntry.setIndexNames(
    (0, "CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpProfileName"),
    (0, "CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpFilterIndex"),
)
if mibBuilder.loadTexts:
    cippfIpFilterStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterStatsEntry.setDescription("An entry in IP Filter stats table. An entry exists in this table for every entry in cippfIpFilterTable.")
_CippfIpFilterHits_Type = Counter64
_CippfIpFilterHits_Object = MibTableColumn
cippfIpFilterHits = _CippfIpFilterHits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 1, 2, 1, 1, 1),
    _CippfIpFilterHits_Type()
)
cippfIpFilterHits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cippfIpFilterHits.setStatus("current")
if mibBuilder.loadTexts:
    cippfIpFilterHits.setDescription("This object specifies the number of packets that are matched the packet filter configuration in cippfIpFilterTable.")
_CiscoIpProtocolFilterMIBConform_ObjectIdentity = ObjectIdentity
ciscoIpProtocolFilterMIBConform = _CiscoIpProtocolFilterMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 2)
)
_CiscoIpProtocolFilterMIBCompl_ObjectIdentity = ObjectIdentity
ciscoIpProtocolFilterMIBCompl = _CiscoIpProtocolFilterMIBCompl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 2, 1)
)
_CiscoIpProtocolFilterMIBGroups_ObjectIdentity = ObjectIdentity
ciscoIpProtocolFilterMIBGroups = _CiscoIpProtocolFilterMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 2, 2)
)
cippfIpFilterEntry.registerAugmentions(
    ("CISCO-IP-PROTOCOL-FILTER-MIB",
     "cippfIpFilterExtEntry")
)
cippfIpFilterExtEntry.setIndexNames(*cippfIpFilterEntry.getIndexNames())

# Managed Objects groups

ciscoIpProtocolFilteringGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 2, 2, 1)
)
ciscoIpProtocolFilteringGroup.setObjects(
      *(("CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpProfileType"),
        ("CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpProfileLastFilterIndex"),
        ("CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpProfileStatus"),
        ("CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIfIpProfileName"),
        ("CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIfIpProfileStatus"),
        ("CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpFilterOrderPosition"),
        ("CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpFilterAction"),
        ("CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpFilterAddressType"),
        ("CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpFilterSrcAddress"),
        ("CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpFilterSrcMask"),
        ("CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpFilterDestAddress"),
        ("CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpFilterDestMask"),
        ("CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpFilterProtocol"),
        ("CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpFilterSrcPortLow"),
        ("CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpFilterSrcPortHigh"),
        ("CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpFilterDestPortLow"),
        ("CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpFilterDestPortHigh"),
        ("CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpFilterPrecedence"),
        ("CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpFilterTos"),
        ("CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpFilterLogEnabled"),
        ("CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpFilterStatus"))
)
if mibBuilder.loadTexts:
    ciscoIpProtocolFilteringGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpProtocolFilteringGroup.setDescription("Configuration parameters for IP Protocol filters.")

ciscoIpProtocolFilterGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 2, 2, 2)
)
ciscoIpProtocolFilterGroup2.setObjects(
      *(("CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpFilterICMPType"),
        ("CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpFilterTCPEstablished"),
        ("CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpFilterFragments"),
        ("CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpFilterICMPCode"))
)
if mibBuilder.loadTexts:
    ciscoIpProtocolFilterGroup2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpProtocolFilterGroup2.setDescription("Configuration parameters for IP Protocol filters. ")

ciscoIpProtocolFilterExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 2, 2, 4)
)
ciscoIpProtocolFilterExtGroup.setObjects(
      *(("CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpFilterExtDescription"),
        ("CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpFilterExtLogLevel"),
        ("CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpFilterExtLogInterval"))
)
if mibBuilder.loadTexts:
    ciscoIpProtocolFilterExtGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpProtocolFilterExtGroup.setDescription("Configuration parameters for logging packet filters.")

ciscoIpProtocolFilterObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 2, 2, 5)
)
ciscoIpProtocolFilterObjectGroup.setObjects(
      *(("CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpFilterSrcIPGroupName"),
        ("CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpFilterDstIPGroupName"),
        ("CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpFilterProtocolGroupName"),
        ("CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpFilterSrcServiceGroupName"),
        ("CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpFilterDstServiceGroupName"),
        ("CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpFilterICMPGroupName"))
)
if mibBuilder.loadTexts:
    ciscoIpProtocolFilterObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpProtocolFilterObjectGroup.setDescription("Configuration parameters for filter groups in a protocol filter.")

ciscoIpProtocolFilterStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 2, 2, 6)
)
ciscoIpProtocolFilterStatsGroup.setObjects(
    ("CISCO-IP-PROTOCOL-FILTER-MIB", "cippfIpFilterHits")
)
if mibBuilder.loadTexts:
    ciscoIpProtocolFilterStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpProtocolFilterStatsGroup.setDescription("This is a group containing objects related to packet filter.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoIpProtocolMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 2, 1, 1)
)
ciscoIpProtocolMIBCompliance.setObjects(
    ("CISCO-IP-PROTOCOL-FILTER-MIB", "ciscoIpProtocolFilteringGroup")
)
if mibBuilder.loadTexts:
    ciscoIpProtocolMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoIpProtocolMIBCompliance.setDescription("The compliance statement for entities implementing the Cisco IP Protocol Filter MIB. OBJECT cippfIpFilterAddressType SYNTAX InetAddressType { ipv4(1) } DESCRIPTION An implementation is only required to support IPv4 addresses. OBJECT cippfIpFilterSrcAddress SYNTAX InetAddress (SIZE(4)) DESCRIPTION An implementation is only required to support IPv4 addresses. OBJECT cippfIpFilterDestAddress SYNTAX InetAddress (SIZE(4)) DESCRIPTION An implementation is only required to support IPv4 addresses.")

ciscoIpProtocolMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 2, 1, 2)
)
ciscoIpProtocolMIBComplianceRev1.setObjects(
      *(("CISCO-IP-PROTOCOL-FILTER-MIB", "ciscoIpProtocolFilteringGroup"),
        ("CISCO-IP-PROTOCOL-FILTER-MIB", "ciscoIpProtocolFilterGroup2"))
)
if mibBuilder.loadTexts:
    ciscoIpProtocolMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoIpProtocolMIBComplianceRev1.setDescription("The compliance statement for entities implementing the Cisco IP Protocol Filter MIB. OBJECT cippfIpFilterAddressType SYNTAX InetAddressType { ipv4(1) } DESCRIPTION An implementation is only required to support IPv4 addresses. OBJECT cippfIpFilterSrcAddress SYNTAX InetAddress (SIZE(4)) DESCRIPTION An implementation is only required to support IPv4 addresses. OBJECT cippfIpFilterDestAddress SYNTAX InetAddress (SIZE(4)) DESCRIPTION An implementation is only required to support IPv4 addresses. OBJECT cippfIpFilterOrderPosition MIN-ACCESS read-only DESCRIPTION Write access is not required. OBJECT cippfIpProfileType MIN-ACCESS read-only DESCRIPTION Write access is not required. ")

ciscoIpProtocolMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 278, 2, 1, 3)
)
ciscoIpProtocolMIBComplianceRev2.setObjects(
      *(("CISCO-IP-PROTOCOL-FILTER-MIB", "ciscoIpProtocolFilteringGroup"),
        ("CISCO-IP-PROTOCOL-FILTER-MIB", "ciscoIpProtocolFilterStatsGroup"))
)
if mibBuilder.loadTexts:
    ciscoIpProtocolMIBComplianceRev2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIpProtocolMIBComplianceRev2.setDescription("The compliance statement for entities implementing the Cisco IP Protocol Filter MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IP-PROTOCOL-FILTER-MIB",
    **{"CippfIpFilterProfileName": CippfIpFilterProfileName,
       "ciscoIpProtocolMIB": ciscoIpProtocolMIB,
       "ciscoIpProtocolFilterMIBNotifs": ciscoIpProtocolFilterMIBNotifs,
       "ciscoIpProtocolFilterMIBObjects": ciscoIpProtocolFilterMIBObjects,
       "cippfIpFilterConfig": cippfIpFilterConfig,
       "cippfIpProfileTable": cippfIpProfileTable,
       "cippfIpProfileEntry": cippfIpProfileEntry,
       "cippfIpProfileName": cippfIpProfileName,
       "cippfIpProfileType": cippfIpProfileType,
       "cippfIpProfileLastFilterIndex": cippfIpProfileLastFilterIndex,
       "cippfIpProfileStatus": cippfIpProfileStatus,
       "cippfIfIpProfileTable": cippfIfIpProfileTable,
       "cippfIfIpProfileEntry": cippfIfIpProfileEntry,
       "cippfIfIpProfileDirection": cippfIfIpProfileDirection,
       "cippfIfIpProfileName": cippfIfIpProfileName,
       "cippfIfIpProfileStatus": cippfIfIpProfileStatus,
       "cippfIpFilterTable": cippfIpFilterTable,
       "cippfIpFilterEntry": cippfIpFilterEntry,
       "cippfIpFilterIndex": cippfIpFilterIndex,
       "cippfIpFilterOrderPosition": cippfIpFilterOrderPosition,
       "cippfIpFilterAction": cippfIpFilterAction,
       "cippfIpFilterAddressType": cippfIpFilterAddressType,
       "cippfIpFilterSrcAddress": cippfIpFilterSrcAddress,
       "cippfIpFilterSrcMask": cippfIpFilterSrcMask,
       "cippfIpFilterDestAddress": cippfIpFilterDestAddress,
       "cippfIpFilterDestMask": cippfIpFilterDestMask,
       "cippfIpFilterProtocol": cippfIpFilterProtocol,
       "cippfIpFilterSrcPortLow": cippfIpFilterSrcPortLow,
       "cippfIpFilterSrcPortHigh": cippfIpFilterSrcPortHigh,
       "cippfIpFilterDestPortLow": cippfIpFilterDestPortLow,
       "cippfIpFilterDestPortHigh": cippfIpFilterDestPortHigh,
       "cippfIpFilterPrecedence": cippfIpFilterPrecedence,
       "cippfIpFilterTos": cippfIpFilterTos,
       "cippfIpFilterLogEnabled": cippfIpFilterLogEnabled,
       "cippfIpFilterStatus": cippfIpFilterStatus,
       "cippfIpFilterICMPType": cippfIpFilterICMPType,
       "cippfIpFilterTCPEstablished": cippfIpFilterTCPEstablished,
       "cippfIpFilterFragments": cippfIpFilterFragments,
       "cippfIpFilterICMPCode": cippfIpFilterICMPCode,
       "cippfIpFilterSrcIPGroupName": cippfIpFilterSrcIPGroupName,
       "cippfIpFilterDstIPGroupName": cippfIpFilterDstIPGroupName,
       "cippfIpFilterProtocolGroupName": cippfIpFilterProtocolGroupName,
       "cippfIpFilterSrcServiceGroupName": cippfIpFilterSrcServiceGroupName,
       "cippfIpFilterDstServiceGroupName": cippfIpFilterDstServiceGroupName,
       "cippfIpFilterICMPGroupName": cippfIpFilterICMPGroupName,
       "cippfIpFilterExtTable": cippfIpFilterExtTable,
       "cippfIpFilterExtEntry": cippfIpFilterExtEntry,
       "cippfIpFilterExtDescription": cippfIpFilterExtDescription,
       "cippfIpFilterExtLogLevel": cippfIpFilterExtLogLevel,
       "cippfIpFilterExtLogInterval": cippfIpFilterExtLogInterval,
       "cippfIpFilterStats": cippfIpFilterStats,
       "cippfIpFilterStatsTable": cippfIpFilterStatsTable,
       "cippfIpFilterStatsEntry": cippfIpFilterStatsEntry,
       "cippfIpFilterHits": cippfIpFilterHits,
       "ciscoIpProtocolFilterMIBConform": ciscoIpProtocolFilterMIBConform,
       "ciscoIpProtocolFilterMIBCompl": ciscoIpProtocolFilterMIBCompl,
       "ciscoIpProtocolMIBCompliance": ciscoIpProtocolMIBCompliance,
       "ciscoIpProtocolMIBComplianceRev1": ciscoIpProtocolMIBComplianceRev1,
       "ciscoIpProtocolMIBComplianceRev2": ciscoIpProtocolMIBComplianceRev2,
       "ciscoIpProtocolFilterMIBGroups": ciscoIpProtocolFilterMIBGroups,
       "ciscoIpProtocolFilteringGroup": ciscoIpProtocolFilteringGroup,
       "ciscoIpProtocolFilterGroup2": ciscoIpProtocolFilterGroup2,
       "ciscoIpProtocolFilterExtGroup": ciscoIpProtocolFilterExtGroup,
       "ciscoIpProtocolFilterObjectGroup": ciscoIpProtocolFilterObjectGroup,
       "ciscoIpProtocolFilterStatsGroup": ciscoIpProtocolFilterStatsGroup}
)
